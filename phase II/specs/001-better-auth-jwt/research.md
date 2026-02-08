# Research: Better Auth JWT Integration

## Decision: JWT library on backend
**Rationale**: Chose PyJWT over python-jose because PyJWT is widely used in FastAPI tutorials, has simple HS256 support, and matches the shared secret approach required by the project. Python-jose is more OIDC-focused and would be overkill for this implementation.
**Alternatives considered**: 
- python-jose: More OIDC-focused, but overkill for this simple HS256 shared secret approach
- jwt module from Python standard library: Would require more manual implementation of verification logic

## Decision: Token storage on frontend
**Rationale**: Chose Better Auth session cookie + explicit JWT issuance/attachment mechanism. This provides better security by avoiding XSS vulnerabilities that could occur with localStorage. This requires manual header addition in the API client but offers superior security.
**Alternatives considered**: 
- HTTP-only cookie via Better Auth default: Would be more secure but harder to access for API calls
- localStorage: Vulnerable to XSS attacks

## Decision: JWT verification method
**Rationale**: Chose global middleware approach over per-route dependencies. Global middleware is cleaner and applies to all /api/* routes automatically, reducing code duplication and ensuring consistent authentication enforcement.
**Alternatives considered**: 
- Per-route dependencies: More granular control but repetitive and prone to missing authentication on new routes

## Decision: Expiry duration
**Rationale**: Chose 7 days expiry as recommended in the project description. This balances usability for hackathon demo with security considerations. Will add notes about refresh mechanisms if needed in future phases.
**Alternatives considered**: 
- Shorter durations (15-60 minutes): More secure but would require refresh tokens and more complex UX

## Decision: Error responses
**Rationale**: Chose minimal 401 JSON responses {"detail": "Unauthorized"} to follow security best practices and avoid leaking sensitive information about the system.
**Alternatives considered**: 
- Detailed error responses: Could leak information about system internals or aid attackers

## Decision: Shared secret management
**Rationale**: Chose single symmetric BETTER_AUTH_SECRET environment variable for HS256 algorithm. This is simplest for the shared secret approach and matches the project description. Asymmetric keys (JWKS) would be more advanced than needed for phase 2.
**Alternatives considered**: 
- Separate signing/verification keys: More complex asymmetric approach with JWKS, overkill for phase 2

## Research Findings

### Better Auth JWT Plugin
- Better Auth provides built-in JWT capabilities through its session management
- Can configure JWT token issuance upon successful authentication
- Provides methods to retrieve JWT tokens for API requests

### FastAPI Security Patterns
- FastAPI supports dependency injection for authentication
- Can implement JWT verification as a dependency using PyJWT
- Middleware approach allows global authentication enforcement

### PyJWT Usage
- Simple API for encoding/decoding JWT tokens
- Supports HS256 algorithm with shared secrets
- Well-documented integration with FastAPI

### Frontend API Client Patterns
- Next.js projects commonly use axios or fetch with interceptors
- Can implement token attachment in a centralized API client
- Better Auth provides session information that can be converted to JWT for API calls