---
id: "2"
title: "spec-better-auth-jwt-integration"
stage: "spec"
date_iso: "2026-01-20"
surface: "agent"
model: "Qwen"
feature: "better-auth-jwt"
branch: "001-better-auth-jwt"
user: "user"
command: "/sp.specify"
labels: ["spec", "authentication", "jwt", "security"]
spec: "@specs/features/authentication.md"
ticket: "null"
adr: "null"
pr: "null"
files_yaml:
  - "specs/001-better-auth-jwt/spec.md"
  - "specs/001-better-auth-jwt/checklists/requirements.md"
tests_yaml: []
links:
  spec: "@specs/features/authentication.md"
  ticket: null
  adr: null
  pr: null
---

# Feature Specification for Better Auth JWT Integration

## Original Prompt

User Authentication for Hackathon Phase 2 Todo Full-Stack Web App Target audience: Claude Code (AI coding agent) + human reviewers evaluating the spec-driven implementation process Focus: - Securely enable multi-user support via Better Auth on Next.js frontend - Issue and attach JWT tokens to all API requests - Verify JWTs on FastAPI backend with shared secret to enforce user ownership on every task operation - Achieve complete user isolation without sessions or shared DB calls between frontend/backend Success criteria: - Better Auth configured with JWT plugin enabled on frontend to issue tokens on successful sign-in/signup - Frontend API client (/lib/api.ts or equivalent) automatically attaches Authorization: Bearer <token> header to every backend call - FastAPI includes middleware/dependency that extracts, verifies JWT using BETTER_AUTH_SECRET, decodes user_id, and rejects with 401 if invalid/missing/expired - All task-related API endpoints (CRUD + complete toggle) filter operations strictly by the authenticated user_id from JWT (no access to other users' data) - Shared secret (BETTER_AUTH_SECRET) is used identically on both sides via environment variable (no hard-coding) - Spec file @specs/features/authentication.md fully documents: flow diagram (text-based), responsibilities per layer, security guarantees, required config changes - End-to-end testable: user A cannot see/modify user B's tasks; unauthenticated requests receive 401 - No manual token handling required in application code (handled by libraries + middleware) Constraints: - Use only Better Auth (with JWT plugin) for frontend auth; no NextAuth/Auth.js or other alternatives - Backend verification uses PyJWT (or equivalent) to decode/verify signature — no database session lookup for auth - JWT payload must include at minimum: user_id (string), email; expiry configurable (default/recommended 7 days) - Environment variable BETTER_AUTH_SECRET must be identical in frontend and backend .env files - All changes must be spec-driven: implement only what is described in @specs/features/authentication.md after this specify step - Monorepo respected: frontend/CLAUDE.md patterns for API client, backend/CLAUDE.md for middleware/routes - Phase: phase2-web (includes authentication feature) - Word count / length: concise spec (800-1500 words in the resulting markdown file) Not building: - Full OAuth/social login providers (email/password only for this phase) - Refresh tokens or token rotation (simple JWT expiry is sufficient) - Role-based access control (RBAC) or admin features - Database schema changes for auth (users table managed by Better Auth) - Frontend UI for signup/signin forms (focus on auth flow + token handling) - Rate limiting, CSRF beyond Better Auth defaults, or advanced security headers - Chatbot integration (phase 3)

## Response Summary

Created a comprehensive feature specification for the Better Auth JWT integration. The specification includes:

- User stories covering secure registration/login, task operations with proper isolation, and automatic token management
- Functional requirements detailing authentication, authorization, token handling, and security measures
- Key entities (User and Task) with their properties
- Success criteria with measurable outcomes for authentication, authorization, and security

Also created a quality checklist to validate the specification completeness. The specification adheres to all constraints specified in the original request, focusing on JWT-based authentication with Better Auth while ensuring complete user isolation.

## Outcome

The feature specification is complete and ready for the planning phase. It provides clear requirements and acceptance criteria for implementing the Better Auth JWT integration with proper security measures and user isolation.