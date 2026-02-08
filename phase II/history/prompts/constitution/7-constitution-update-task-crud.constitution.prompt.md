---
id: "7"
title: "constitution-update-task-crud"
stage: "constitution"
date_iso: "2026-01-20"
surface: "agent"
model: "Qwen"
feature: "task-crud-ops"
branch: "002-task-crud-ops"
user: "user"
command: "/sp.constitution"
labels: ["constitution", "task-management", "security"]
spec: "null"
ticket: "null"
adr: "null"
pr: "null"
files_yaml:
  - ".specify/memory/constitution.md"
tests_yaml: []
links:
  spec: "null"
  ticket: null
  adr: null
  pr: null
---

# Constitution Update for Task CRUD Operations

## Original Prompt

Project: Hackathon Phase 2 – Todo Full-Stack Web Application (Task CRUD Operations Spec)

Core principles:
- Strict user ownership and data isolation: Every task belongs exclusively to one user; no cross-user access or visibility is allowed under any circumstances
- RESTful consistency: All task operations follow standard HTTP methods and resource-oriented URLs with user_id in path for explicit ownership enforcement
- Persistent and relational integrity: Tasks are stored in Neon Serverless PostgreSQL with proper foreign key to users table; use SQLModel for type-safe, declarative ORM operations
- Spec-driven purity: Implementation must follow written specifications exactly; no ad-hoc features or manual code outside the Claude Code + Spec-Kit workflow
- Developer clarity: Clear separation between backend (API logic + DB) and frontend (UI + API consumption); changes must be traceable via spec references

Key standards:
- API endpoints: Strictly use /api/{user_id}/tasks (and sub-routes) as defined in project; no deviation from the listed methods (GET list, POST create, GET detail, PUT update, DELETE, PATCH /complete)
- Request validation: Title required (1-200 characters), description optional (≤1000 characters); use Pydantic/SQLModel for request/response models
- Ownership enforcement: Backend must verify task.user_id == authenticated user_id (from JWT, provided by Spec 1 middleware) on every read/write operation
- Error handling: Return appropriate HTTP status + JSON detail: 401 (unauthorized), 403 (forbidden – ownership mismatch), 404 (not found), 422 (validation error)
- Database schema: tasks table must include: id (int PK), user_id (str FK → users.id), title (str not null), description (text nullable), completed (bool default false), created_at (timestamp), updated_at (timestamp)
- Indexing: Add index on tasks.user_id and tasks.completed for efficient filtering (even if advanced filtering is in Spec 3)
- Spec location: Canonical definition in @specs/features/task-crud.md; cross-reference @specs/api/rest-endpoints.md and @specs/database/schema.md
- Frontend patterns: Use Tailwind CSS for responsive UI, server components by default, client components only for interactivity; API calls via /lib/api.ts with JWT attachment (from Spec 1)

Constraints:
- All operations require authenticated JWT token (enforced by Spec 1 middleware); unauthenticated requests receive 401
- No additional fields in tasks table for this spec (due_date, priority, categories, etc. deferred or out of scope)
- No pagination, filtering by status, or sorting in this spec (handled in Spec 3)
- No bulk operations (e.g., delete multiple, complete all)
- Users table managed exclusively by Better Auth; no manual user creation in this spec
- Phase restriction: This spec belongs to phase2-web (features: task-crud, authentication)
- Monorepo structure: Respect frontend/, backend/, specs/ folders; update relevant CLAUDE.md files if patterns change

Success criteria:
- Logged-in user can create a task → see it in their list → read details → update title/description → toggle complete status → delete it
- Attempting to access/modify/delete another user's task returns 403 or 404 (never exposes other users' data)
- Database correctly associates task with user_id from JWT; queries are filtered by user_id
- API responses match expected shapes: list returns array of tasks, single task returns object, create returns created object, etc.
- Frontend UI is responsive, intuitive, and uses Tailwind; shows loading/error states appropriately
- @specs/features/task-crud.md contains: user stories, per-operation acceptance criteria, request/response examples, ownership rules
- Zero data leakage across users verifiable through multi-user testing
- All CRUD operations traceable back to spec sections

## Response Summary

Updated the project constitution at `.specify/memory/constitution.md` with the new principles for the Task CRUD Operations spec. The updated constitution includes:

- New core principles for task management (strict user ownership, RESTful consistency, persistent integrity)
- Additional standards for API endpoints, request validation, ownership enforcement, database schema, indexing, and frontend patterns
- Development constraints for task operations (no additional fields, no pagination/filtering, no bulk operations)
- Development workflow requirements for task CRUD implementation

The constitution version has been incremented from 1.0.0 to 1.1.0 to reflect the addition of new principles and standards for the Task CRUD Operations feature.

## Outcome

The project constitution has been successfully updated with all the specified principles and standards for the Hackathon Phase 2 Task CRUD Operations feature. The document now serves as the governing framework for all development activities related to this project, ensuring consistent implementation of security and task management requirements.