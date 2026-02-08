---
id: "1"
title: "constitution-update-hackathon-phase2"
stage: "constitution"
date_iso: "2026-01-20"
surface: "agent"
model: "Qwen"
feature: "authentication"
branch: "main"
user: "user"
command: "/sp.constitution"
labels: ["constitution", "authentication", "security"]
spec: "null"
ticket: "null"
adr: "null"
pr: "null"
files_yaml:
  - ".specify/memory/constitution.md"
tests_yaml: []
links:
  spec: "@specs/features/authentication.md"
  ticket: null
  adr: null
  pr: null
---

# Constitution Update for Hackathon Phase 2

## Original Prompt

Project: Hackathon Phase 2 – Todo Full-Stack Web Application (User Authentication Spec)

Core principles:
- Secure multi-user isolation: Every user can only see and modify their own tasks — no data leakage between users
- Stateless authentication: Use JWT tokens for independent verification by frontend and backend without shared sessions
- Spec-driven development: All implementation decisions must be derived from written specifications (no manual coding outside Claude Code + Spec-Kit workflow)
- Consistency across stack: Authentication behavior must be identical in development and production environments
- Developer experience: Clear separation of concerns between frontend (Better Auth + Next.js) and backend (FastAPI + JWT verification)

Key standards:
- Authentication library: Better Auth (JavaScript/TypeScript) on Next.js frontend only
- Token format: JWT (JSON Web Token) issued by Better Auth with user payload (at minimum: user_id, email)
- Token transmission: Always sent in Authorization: Bearer <token> header for every API request
- Token verification: FastAPI backend must verify signature using the exact same secret (BETTER_AUTH_SECRET) as frontend
- User matching: Every API endpoint must extract user_id from verified JWT and enforce it against the {user_id} path parameter
- Error handling: Return 401 Unauthorized for missing/invalid/expired tokens; never leak internal errors
- Environment variable: Shared secret stored only in BETTER_AUTH_SECRET (never hard-coded)
- Spec referencing: Use @specs/features/authentication.md as the canonical location for this feature
- Documentation: All auth-related changes must be reflected in specs/api/rest-endpoints.md and relevant CLAUDE.md files

Constraints:
- No session-based auth on backend (stateless JWT only)
- No direct database calls from frontend to Neon PostgreSQL (all data via FastAPI)
- Users table is managed automatically by Better Auth (id: string, email: string, name: string, created_at: timestamp)
- JWT expiry: Must be configurable (recommended default: 7 days)
- No additional authentication libraries allowed (only Better Auth + JWT verification in FastAPI)
- Monorepo structure must be respected: frontend/, backend/, specs/, .specify/config.yaml
- Phase restriction: This spec belongs to phase2-web (features: task-crud, authentication)

Success criteria:
- User can sign up and sign in via Next.js frontend using Better Auth
- After login, frontend automatically attaches valid JWT to every API call
- Backend rejects all API requests without valid JWT (401 response)
- Backend correctly decodes JWT and enforces user_id ownership on every task operation
- No task from User A is visible or modifiable by User B (verified through multi-user testing)
- Authentication works end-to-end without manual token handling by developer
- Spec file @specs/features/authentication.md contains complete description of flow, responsibilities, and security guarantees
- Zero security anti-patterns (hard-coded secrets, missing verification, leaking user data)

## Response Summary

Updated the project constitution at `.specify/memory/constitution.md` with the specified principles for the Hackathon Phase 2 project. The new constitution includes:

- Core principles for secure multi-user isolation, stateless authentication, spec-driven development, consistency across stack, and developer experience
- Additional standards for authentication library, token format, transmission, verification, user matching, error handling, environment configuration, and documentation
- Development constraints for authentication, database access, user management, JWT expiry, library usage, monorepo structure, and phase restrictions
- Development workflow requirements for authentication implementation, testing, spec referencing, validation, and security audits
- Governance guidelines for how the constitution applies to the project

The constitution is versioned at 1.0.0 with ratification and amendment dates set to 2026-01-20.

## Outcome

The project constitution has been successfully updated with all the specified principles and standards for the Hackathon Phase 2 authentication feature. The document serves as the governing framework for all development activities related to this project, ensuring consistent implementation of security and authentication requirements.