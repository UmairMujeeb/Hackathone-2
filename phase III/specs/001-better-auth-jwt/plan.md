# Implementation Plan: Better Auth JWT Integration

**Branch**: `001-better-auth-jwt` | **Date**: 2026-01-20 | **Spec**: [link to spec](./spec.md)
**Input**: Feature specification from `/specs/001-better-auth-jwt/spec.md`

**Note**: This template is filled in by the `/sp.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

This plan outlines the implementation of JWT-based authentication using Better Auth on the frontend and FastAPI on the backend. The solution will enable secure multi-user support with complete user isolation, where each user can only access their own tasks. The implementation will follow a stateless authentication approach using JWT tokens that are issued upon successful login and verified on the backend using a shared secret.

## Technical Context

**Language/Version**: Python 3.11 (backend), JavaScript/TypeScript (frontend Next.js)
**Primary Dependencies**: Better Auth (frontend), FastAPI (backend), PyJWT (backend JWT verification)
**Storage**: PostgreSQL (Neon database) - users table managed by Better Auth, tasks table for user-specific data
**Testing**: pytest (backend), Jest/React Testing Library (frontend)
**Target Platform**: Web application (Next.js frontend + FastAPI backend)
**Project Type**: Web application (monorepo with separate frontend and backend)
**Performance Goals**: Sub-second authentication token verification, minimal overhead for authenticated requests
**Constraints**: Must use Better Auth for frontend authentication, PyJWT for backend verification, stateless JWT tokens only
**Scale/Scope**: Support multiple users with complete data isolation, JWT token validity for 7 days by default

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- ✅ Secure Multi-User Isolation: Implementation will ensure users can only see and modify their own tasks
- ✅ Stateless Authentication: Using JWT tokens for independent verification by frontend and backend
- ✅ Spec-Driven Development: All implementation decisions will be derived from written specifications
- ✅ Consistency Across Stack: Authentication behavior will be identical in development and production
- ✅ Developer Experience: Clear separation of concerns between frontend and backend
- ✅ Authentication Library Standard: Using Better Auth for frontend authentication
- ✅ Token Format Standard: Using JWT with user_id and email in payload
- ✅ Token Transmission Standard: Using Authorization: Bearer <token> header
- ✅ Token Verification Standard: Using same BETTER_AUTH_SECRET on both sides
- ✅ User Matching Standard: Extracting user_id from JWT and enforcing against path parameters
- ✅ Error Handling Standard: Returning 401 Unauthorized for invalid tokens
- ✅ Environment Configuration Standard: Using BETTER_AUTH_SECRET environment variable
- ✅ No Session-Based Authentication: Using stateless JWT only, no server-side sessions
- ✅ No Direct Database Access from Frontend: All data accessed through FastAPI
- ✅ Limited Authentication Libraries: Only Better Auth and PyJWT as specified

## Project Structure

### Documentation (this feature)

```text
specs/001-better-auth-jwt/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (/sp.plan command)
├── data-model.md        # Phase 1 output (/sp.plan command)
├── quickstart.md        # Phase 1 output (/sp.plan command)
├── contracts/           # Phase 1 output (/sp.plan command)
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)

```text
backend/
├── src/
│   ├── models/
│   │   ├── user.py      # User model (managed by Better Auth)
│   │   └── task.py      # Task model with user association
│   ├── services/
│   │   └── auth.py      # Authentication service
│   ├── api/
│   │   ├── auth.py      # Authentication endpoints
│   │   └── tasks.py     # Task endpoints with JWT verification
│   ├── dependencies/
│   │   └── auth.py      # JWT verification dependency
│   └── main.py          # FastAPI app entry point
└── tests/
    ├── unit/
    ├── integration/
    └── contract/

frontend/
├── src/
│   ├── components/
│   ├── pages/
│   ├── lib/
│   │   └── api.ts       # API client with JWT token attachment
│   └── contexts/
│       └── auth.tsx     # Authentication context
├── pages/
│   ├── api/
│   │   └── auth/
│   │       └── [...nextauth].ts  # Better Auth configuration
│   └── _app.tsx         # App wrapper
└── tests/
    ├── unit/
    └── integration/

specs/
└── 001-better-auth-jwt/ # This feature's specifications
```

**Structure Decision**: Web application with separate frontend (Next.js) and backend (FastAPI) following the monorepo structure. The frontend handles user authentication via Better Auth and automatically attaches JWT tokens to API requests. The backend verifies JWT tokens using PyJWT and enforces user-specific data access.

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| [N/A] | [No violations identified] | [All constitutional principles followed] |
