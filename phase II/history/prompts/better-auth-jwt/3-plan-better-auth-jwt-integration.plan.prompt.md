---
id: "3"
title: "plan-better-auth-jwt-integration"
stage: "plan"
date_iso: "2026-01-20"
surface: "agent"
model: "Qwen"
feature: "better-auth-jwt"
branch: "001-better-auth-jwt"
user: "user"
command: "/sp.plan"
labels: ["plan", "authentication", "jwt", "security"]
spec: "./spec.md"
ticket: "null"
adr: "null"
pr: "null"
files_yaml:
  - "specs/001-better-auth-jwt/plan.md"
  - "specs/001-better-auth-jwt/research.md"
  - "specs/001-better-auth-jwt/data-model.md"
  - "specs/001-better-auth-jwt/quickstart.md"
  - "specs/001-better-auth-jwt/contracts/api-contract.md"
tests_yaml: []
links:
  spec: "./spec.md"
  ticket: null
  adr: null
  pr: null
---

# Implementation Plan for Better Auth JWT Integration

## Original Prompt

Create:
- High-level architecture sketch (text-based diagram) showing frontend (Next.js + Better Auth) → JWT issuance → API calls with Bearer token → FastAPI middleware verification → user_id extraction → task data filtering
- Section structure for the final implementation plan in @specs/features/authentication.md (e.g., 1. Overview & Flow, 2. Frontend Responsibilities, 3. Backend Responsibilities, 4. Shared Configuration, 5. Security Guarantees, 6. Implementation Tasks)
- Research approach: Use existing project docs + Better Auth official JWT plugin guide + FastAPI security patterns (PyJWT for verification) — concurrent research while planning (no full upfront research block)
- Quality validation: Cross-check against constitution success criteria (user isolation, 401 on invalid tokens, no data leakage) + spec-driven traceability (every task references a spec section)

Decisions needing documentation (list important choices with options and tradeoffs):
- JWT library on backend: PyJWT vs python-jose — choose PyJWT (widely used in FastAPI tutorials, simple HS256 support, matches shared secret approach) vs python-jose (more OIDC-focused, but overkill here)
- Token storage on frontend: HTTP-only cookie (via Better Auth default) vs localStorage — choose Better Auth session cookie + explicit JWT issuance/attachment (better security, avoids XSS) but requires manual header addition in API client
- JWT verification method: Dependency injection per route vs global middleware — choose global middleware (cleaner, applies to all /api/* routes automatically) vs per-route deps (more granular but repetitive)
- Expiry duration: 7 days (recommended in project) vs shorter (15-60 min) — choose 7 days (balances usability for hackathon demo vs security) with note on refresh if needed later
- Error responses: Simple 401 JSON {"detail": "Unauthorized"} vs detailed (leaks info) — choose minimal (security best practice)
- Shared secret management: Single BETTER_AUTH_SECRET env var vs separate signing/verification keys — choose single symmetric secret (simplest for HS256, matches project description) vs asymmetric (JWKS, more advanced but overkill for phase 2)

Testing strategy (validation checks based on acceptance criteria):
- Unit/integration tests (via Claude Code suggestions): 
  - Frontend: Mock login → check token in headers on API call
  - Backend: Mock JWT in header → verify decode → correct user_id extraction; invalid/expired/missing → 401
- Manual multi-user testing: Create user A + tasks → login as user B → confirm no tasks visible/modifiable
- Edge cases: Expired token (401), malformed token (401), wrong user_id in path vs JWT (403 or 401), unauthenticated requests to /api/... (401)
- Spec validation: Ensure @specs/features/authentication.md covers full flow; cross-reference with @specs/api/rest-endpoints.md updates (auth required note)
- End-to-end: Run frontend + backend → signup/signin → create task → logout → try access (should fail)

Technical details:
- Follow spec-driven workflow: All tasks generated from this plan reference @specs/features/authentication.md sections
- Use Better Auth JWT plugin: Enable in auth config → exposes /api/auth/jwt or similar for token retrieval (or use session to derive)
- Frontend: Update /lib/api.ts (or fetch wrapper) to get token from Better Auth session/useSession and attach Authorization header
- Backend: Implement FastAPI middleware/dependency using PyJWT to decode/verify with BETTER_AUTH_SECRET (HS256), extract user_id, attach to request.state.user for routes
- Enforce ownership: In every task route, check request.state.user.id == path user_id (or remove user_id from path if token is trusted source)
- Align with monorepo: Update frontend/CLAUDE.md (API client patterns), backend/CLAUDE.md (middleware example), root CLAUDE.md (auth overview)
- No manual coding outside Claude Code: Plan breaks into atomic tasks (e.g., "Add JWT plugin to auth.ts", "Create verify_token dependency", "Update api client to attach token")

## Response Summary

Created a comprehensive implementation plan for the Better Auth JWT integration. The plan includes:

- Technical context with language versions, dependencies, and constraints
- Constitution check ensuring all principles are followed
- Project structure outlining frontend and backend components
- Research findings with key decisions documented
- Data model defining User and Task entities
- API contracts specifying authentication flow and protected endpoints
- Quickstart guide for setting up and using the authentication system
- Agent context updated with new technology stack information

The plan addresses all requirements from the original prompt, including the architecture sketch, section structure, research approach, and quality validation. Key decisions were made regarding JWT library selection, token storage, verification method, expiry duration, error responses, and secret management.

## Outcome

The implementation plan is complete and ready for the next phase. It provides a clear roadmap for implementing the Better Auth JWT integration with proper security measures and user isolation. The plan includes all necessary documentation, contracts, and guidelines for development.