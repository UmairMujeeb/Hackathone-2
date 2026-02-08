# Feature Specification: Better Auth JWT Integration

**Feature Branch**: `001-better-auth-jwt`
**Created**: 2026-01-20
**Status**: Draft
**Input**: User description: "User Authentication for Hackathon Phase 2 Todo Full-Stack Web App Target audience: Claude Code (AI coding agent) + human reviewers evaluating the spec-driven implementation process Focus: - Securely enable multi-user support via Better Auth on Next.js frontend - Issue and attach JWT tokens to all API requests - Verify JWTs on FastAPI backend with shared secret to enforce user ownership on every task operation - Achieve complete user isolation without sessions or shared DB calls between frontend/backend Success criteria: - Better Auth configured with JWT plugin enabled on frontend to issue tokens on successful sign-in/signup - Frontend API client (/lib/api.ts or equivalent) automatically attaches Authorization: Bearer <token> header to every backend call - FastAPI includes middleware/dependency that extracts, verifies JWT using BETTER_AUTH_SECRET, decodes user_id, and rejects with 401 if invalid/missing/expired - All task-related API endpoints (CRUD + complete toggle) filter operations strictly by the authenticated user_id from JWT (no access to other users' data) - Shared secret (BETTER_AUTH_SECRET) is used identically on both sides via environment variable (no hard-coding) - Spec file @specs/features/authentication.md fully documents: flow diagram (text-based), responsibilities per layer, security guarantees, required config changes - End-to-end testable: user A cannot see/modify user B's tasks; unauthenticated requests receive 401 - No manual token handling required in application code (handled by libraries + middleware) Constraints: - Use only Better Auth (with JWT plugin) for frontend auth; no NextAuth/Auth.js or other alternatives - Backend verification uses PyJWT (or equivalent) to decode/verify signature — no database session lookup for auth - JWT payload must include at minimum: user_id (string), email; expiry configurable (default/recommended 7 days) - Environment variable BETTER_AUTH_SECRET must be identical in frontend and backend .env files - All changes must be spec-driven: implement only what is described in @specs/features/authentication.md after this specify step - Monorepo respected: frontend/CLAUDE.md patterns for API client, backend/CLAUDE.md for middleware/routes - Phase: phase2-web (includes authentication feature) - Word count / length: concise spec (800-1500 words in the resulting markdown file) Not building: - Full OAuth/social login providers (email/password only for this phase) - Refresh tokens or token rotation (simple JWT expiry is sufficient) - Role-based access control (RBAC) or admin features - Database schema changes for auth (users table managed by Better Auth) - Frontend UI for signup/signin forms (focus on auth flow + token handling) - Rate limiting, CSRF beyond Better Auth defaults, or advanced security headers - Chatbot integration (phase 3)"

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Secure User Registration and Login (Priority: P1)

A new user signs up for the application using their email and password. After successful registration, they can log in and access their own tasks exclusively. They should not be able to see or modify tasks belonging to other users.

**Why this priority**: This is the foundational functionality that enables multi-user support. Without secure authentication and user isolation, the application cannot function as intended for multiple users.

**Independent Test**: Can be fully tested by registering a new user, logging in, creating tasks, verifying that the tasks are accessible only to that user, and confirming that attempts to access other users' tasks are rejected.

**Acceptance Scenarios**:

1. **Given** a user is not registered, **When** they submit valid registration details, **Then** they receive a successful registration response and can log in
2. **Given** a user is registered, **When** they submit correct login credentials, **Then** they receive a valid JWT token and gain access to their account
3. **Given** a user has a valid JWT token, **When** they make API requests, **Then** their requests are authenticated and authorized based on their user ID

---

### User Story 2 - Secure Task Operations (Priority: P1)

An authenticated user performs CRUD operations on their tasks. The system ensures that users can only create, read, update, and delete their own tasks, with no access to other users' data.

**Why this priority**: This implements the core business functionality with proper security controls. It ensures data privacy and integrity across users.

**Independent Test**: Can be tested by having multiple users create tasks, verifying that each user can only access their own tasks, and confirming that attempts to access other users' tasks result in appropriate rejection.

**Acceptance Scenarios**:

1. **Given** a user is authenticated with a valid JWT, **When** they create a new task, **Then** the task is associated with their user ID and stored securely
2. **Given** a user is authenticated, **When** they request their tasks, **Then** they only receive tasks associated with their user ID
3. **Given** a user is authenticated, **When** they attempt to access another user's tasks, **Then** the request is rejected with a 401 Unauthorized response

---

### User Story 3 - Automatic Token Management (Priority: P2)

The frontend automatically manages JWT tokens for authenticated users, attaching them to all API requests without requiring manual intervention from the application code.

**Why this priority**: This enhances the user experience by providing seamless authentication without requiring developers to manually handle tokens in each API call.

**Independent Test**: Can be tested by verifying that after login, all subsequent API calls automatically include the Authorization header with the Bearer token, and that expired/invalid tokens are handled appropriately.

**Acceptance Scenarios**:

1. **Given** a user is logged in, **When** they make any API request, **Then** the request automatically includes the Authorization: Bearer <token> header
2. **Given** a user's JWT expires or becomes invalid, **When** they make an API request, **Then** they receive a 401 Unauthorized response and are prompted to log in again

---

### Edge Cases

- What happens when a JWT token expires during a long-running operation?
- How does the system handle malformed or tampered JWT tokens?
- What occurs when the shared secret (BETTER_AUTH_SECRET) is not properly configured on either frontend or backend?
- How does the system behave when a user tries to access resources after their account has been deleted?

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST allow users to register with email and password using Better Auth
- **FR-002**: System MUST issue JWT tokens upon successful user registration/login
- **FR-003**: System MUST verify JWT tokens on the FastAPI backend using the shared secret
- **FR-004**: System MUST reject all API requests without valid JWT tokens with a 401 Unauthorized response
- **FR-005**: System MUST filter all task-related operations by the authenticated user's ID extracted from the JWT
- **FR-006**: System MUST automatically attach JWT tokens to all frontend API requests
- **FR-007**: System MUST store the shared secret (BETTER_AUTH_SECRET) in environment variables on both frontend and backend
- **FR-008**: System MUST ensure JWT tokens contain at minimum user_id (string) and email (string)
- **FR-009**: System MUST implement configurable JWT expiry (default recommended: 7 days)
- **FR-010**: System MUST prevent any user from accessing or modifying another user's tasks

### Key Entities

- **User**: Represents an authenticated user with properties: user_id (string), email (string), name (string), created_at (timestamp)
- **Task**: Represents a task entity with properties: id (string), title (string), description (string), completed (boolean), owner_user_id (string), created_at (timestamp), updated_at (timestamp)

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Users can register and log in successfully with email and password, receiving valid JWT tokens
- **SC-002**: 100% of authenticated API requests include valid Authorization: Bearer <token> headers
- **SC-003**: 100% of unauthenticated API requests receive 401 Unauthorized responses
- **SC-004**: Users can only access and modify tasks associated with their own user ID, with zero access to other users' tasks
- **SC-005**: JWT tokens expire after the configured duration (default: 7 days) and require re-authentication
- **SC-006**: The same shared secret (BETTER_AUTH_SECRET) is used consistently on both frontend and backend for token verification
- **SC-007**: End-to-end testing confirms that User A cannot see or modify User B's tasks under any circumstances
- **SC-008**: No manual token handling is required in application code - all token management is handled by libraries and middleware