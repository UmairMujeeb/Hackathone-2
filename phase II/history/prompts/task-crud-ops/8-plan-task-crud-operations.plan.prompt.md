---
id: "8"
title: "plan-task-crud-operations"
stage: "plan"
date_iso: "2026-01-20"
surface: "agent"
model: "Qwen"
feature: "task-crud-ops"
branch: "002-task-crud-ops"
user: "user"
command: "/sp.plan"
labels: ["plan", "task-management", "crud", "security"]
spec: "./spec.md"
ticket: "null"
adr: "null"
pr: "null"
files_yaml:
  - "specs/002-task-crud-ops/plan.md"
  - "specs/002-task-crud-ops/research.md"
  - "specs/002-task-crud-ops/data-model.md"
  - "specs/002-task-crud-ops/quickstart.md"
  - "specs/002-task-crud-ops/contracts/api-contract.md"
tests_yaml: []
links:
  spec: "./spec.md"
  ticket: null
  adr: null
  pr: null
---

# Implementation Plan for Task CRUD Operations

## Original Prompt

Create:
- High-level architecture sketch (text-based diagram) showing: Frontend (Next.js pages/components) ↔ API client with JWT → FastAPI routes → SQLModel CRUD operations → Neon PostgreSQL tasks table (with user_id FK)
- Section structure for the final spec/plan document in @specs/features/task-crud.md: 
  1. Overview & User Stories
  2. Database Model & Schema
  3. API Endpoints & Request/Response Shapes
  4. Backend Implementation Responsibilities
  5. Frontend Implementation Responsibilities
  6. Ownership Enforcement Rules
  7. Error Handling & Validation
  8. Implementation Task Breakdown
- Research approach: Concurrent – reference project docs, Better Auth JWT integration (from Spec 1), FastAPI + SQLModel best practices, official Neon docs if needed; no heavy upfront research
- Quality validation: Trace every major decision back to constitution success criteria + acceptance criteria from @specs/features/task-crud.md; ensure zero cross-user data access

Decisions needing documentation (list important choices with options and tradeoffs):
- Path parameter vs JWT-only for user_id: Keep /api/{user_id}/tasks (explicit in URL as per project spec) vs simplify to /api/tasks and trust JWT user_id — choose keep {user_id} in path (matches original project endpoints, adds defense-in-depth) but document that backend still cross-checks JWT user_id == path user_id
- HTTP methods for toggle complete: PATCH /api/{user_id}/tasks/{id}/complete vs PUT full update — choose PATCH (RESTful for partial update, specific action) vs PUT (simpler but less semantic)
- Task ID type: Integer (auto-increment PK) vs UUID — choose integer (simpler, smaller storage, sufficient for todo app) vs UUID (better for distributed systems, but overkill here)
- Timestamp handling: Use SQLModel’s automatic created_at/updated_at vs manual — choose automatic (via SQLModel field(default_factory=func.now)) for consistency and less boilerplate
- Validation library: Pydantic models via SQLModel vs separate FastAPI request models — choose SQLModel’s built-in Pydantic support (single source of truth for DB + API)
- Frontend state management: React useState + fetch vs TanStack Query / SWR — choose simple fetch + useState/useEffect for phase 2 (no extra deps, sufficient for basic CRUD) vs Query lib (better caching, but adds complexity)

Testing strategy (validation checks based on acceptance criteria):
- Backend-focused:
  - Ownership: Create task as user A → try GET/UPDATE/DELETE with user B’s JWT → expect 403/404
  - Validation: POST with empty title → 422, title >200 chars → 422
  - CRUD flow: Create → list contains it → GET detail matches → update changes fields → toggle complete flips boolean → delete removes from list
- Frontend-focused:
  - UI renders task list correctly after login
  - Create form submits → new task appears without refresh (optimistic or re-fetch)
  - Edit form pre-fills data → save updates list
  - Delete button removes item from UI
- Manual multi-user: Two browser sessions (user A & B) → confirm isolation
- Edge cases: Invalid task ID → 404, malformed JSON → 422, expired JWT → 401 (from Spec 1)
- Spec validation: @specs/features/task-crud.md must cover all user stories + acceptance criteria per endpoint; cross-check with @specs/database/schema.md

Technical details:
- Follow spec-driven workflow: All Claude Code tasks must reference sections in @specs/features/task-crud.md
- Backend:
  - Use SQLModel for Task model (inherit from SQLModel, table=True)
  - Routes in backend/routes/tasks.py or similar; use Depends(get_current_user) from Spec 1 middleware
  - Every route: current_user = Depends(...); if task.user_id != current_user.id → raise HTTPException(403)
  - CRUD operations: session.exec(select(Task).where(Task.user_id == current_user.id ...))
- Frontend:
  - Pages: /app/tasks/page.tsx for list, /app/tasks/[id]/page.tsx for detail/edit
  - Components: TaskList, TaskForm, TaskItem with Tailwind classes
  - API client: Extend /lib/api.ts with methods like createTask, getTasks, toggleComplete etc. (with JWT from Spec 1)
  - Use server components where possible; client components for forms/interactivity
- Align with monorepo:
  - Update backend/CLAUDE.md with SQLModel + ownership patterns
  - Update frontend/CLAUDE.md with component & API client patterns
  - Keep specs/api/rest-endpoints.md in sync (add ownership notes)
- Task breakdown example: "Implement Task SQLModel class", "Create POST /api/{user_id}/tasks endpoint", "Build Task creation form component", etc.

## Response Summary

Created a comprehensive implementation plan for the Task CRUD Operations feature. The plan includes:

- Technical context with language versions, dependencies, and constraints
- Constitution check ensuring all principles are followed
- Project structure outlining frontend and backend components
- Research findings with key decisions documented
- Data model defining Task and User entities
- API contracts specifying all endpoints and their behaviors
- Quickstart guide for setting up and using the task management system
- Agent context updated with new technology stack information

The plan addresses all requirements from the original prompt, including the architecture sketch, section structure, research approach, and quality validation. Key decisions were made regarding path parameters, HTTP methods, ID types, timestamp handling, validation libraries, and frontend state management.

## Outcome

The implementation plan is complete and ready for the next phase. It provides a clear roadmap for implementing the Task CRUD Operations with proper security measures and user isolation. The plan includes all necessary documentation, contracts, and guidelines for development.