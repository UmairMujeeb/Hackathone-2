---
id: 1
title: task-filter-sort-implementation-plan
stage: plan
date: 2026-01-26
model: Qwen Code
feature: 003-task-filter-sort
branch: 003-task-filter-sort
surface: agent
command: sp.plan
labels: ["task", "filtering", "sorting", "api", "frontend"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - specs/003-task-filter-sort/plan.md
  - specs/003-task-filter-sort/research.md
  - specs/003-task-filter-sort/data-model.md
  - specs/003-task-filter-sort/quickstart.md
  - specs/003-task-filter-sort/contracts/task-filter-sort-openapi.yaml
  - specs/003-task-filter-sort/tasks.md
tests:
  - backend/tests/unit/task_filter_sort_test.py
  - frontend/tests/TaskFilterControls.test.tsx
---

# Implementation Plan: Task Filtering and Sorting

## Summary

This plan outlines the implementation of server-side filtering and sorting capabilities for the task list endpoint in the Hackathon Phase 2 Todo Full-Stack Web Application. The solution extends the existing GET /api/{user_id}/tasks endpoint to support query parameters for filtering by completion status (all, pending, completed) and sorting by key fields (created, title, due_date). The frontend will be enhanced with intuitive UI controls (dropdowns) to allow users to select filter and sort options, with dynamic updates to the task list without full page reloads. The implementation maintains strict user data isolation and integrates seamlessly with existing CRUD and authentication features.

## Technical Context

**Language/Version**: Python 3.11 (backend), JavaScript/TypeScript (frontend Next.js)
**Primary Dependencies**: FastAPI (backend), Next.js (frontend), SQLModel (ORM), Neon PostgreSQL (database), Tailwind CSS (styling)
**Storage**: PostgreSQL (Neon database) - tasks table with user_id foreign key to users table managed by Better Auth
**Testing**: pytest (backend), Jest/React Testing Library (frontend)
**Target Platform**: Web application (Next.js frontend + FastAPI backend)
**Project Type**: Web application (monorepo with separate frontend and backend)
**Performance Goals**: Sub-second API response times for filtered/sorted queries, responsive UI with <100ms interaction feedback
**Constraints**: Must use JWT authentication from Spec 1, SQLModel ORM for database operations, Tailwind CSS for responsive UI, maintain user data isolation, use existing database indexes
**Scale/Scope**: Support multiple users with complete data isolation, efficient querying with indexes on user_id and completed fields, up to 1000 tasks per user

## Architecture Sketch

```
Frontend (task list page with filter/sort UI controls)
    ↓ (API client with query params)
API client sends requests like: GET /api/{user_id}/tasks?status=pending&sort=title
    ↓ (JWT token in Authorization header)
FastAPI GET /api/{user_id}/tasks endpoint
    ↓ (SQLModel query with .where() for status + .order_by() for sort)
SELECT * FROM tasks WHERE user_id = '{user_id}' AND (completed = False if status=pending) ORDER BY title ASC
    ↓ (filtered/sorted results)
Neon PostgreSQL database
```

## Section Structure for @specs/features/task-filtering.md

1. Overview & User Value
2. Query Parameter Definitions & Validation
3. Backend Query Logic & Optimization
4. Frontend UI Controls & State Management
5. Integration with Existing Specs (Auth + CRUD)
6. Error & Edge Case Handling
7. Performance Considerations
8. Implementation Task Breakdown

## Research Approach

Concurrent research referencing:
- FastAPI query parameter patterns and validation
- SQLModel filtering and sorting documentation
- Next.js URLSearchParams and useSearchParams hooks for client-side parameter handling
- Tailwind CSS for responsive UI components

## Key Decisions

### Query Parameter Style
**Decision**: Use "pending" | "completed" | "all" for status parameter
**Rationale**: Clear and matches common terminology in todo applications
**Alternatives considered**: Boolean values (completed=true/false) - rejected as less readable

### Sort Direction Handling
**Decision**: Use implicit defaults (created/due_date = descending, title = ascending)
**Rationale**: Simpler API for phase 2 implementation
**Alternatives considered**: Explicit sort direction parameter - rejected as increasing complexity

### Due Date Sort Behavior
**Decision**: Return 400 Bad Request when sort=due_date is requested but field doesn't exist
**Rationale**: Prevents silent failures and makes it clear to API consumers
**Alternatives considered**: Ignore and log, fallback to created date - rejected as masking the feature limitation

### Frontend State Management
**Decision**: Use URL query parameters only for state management
**Rationale**: Provides shareable links and bookmarkable states
**Alternatives considered**: Local state only, hybrid approach - rejected for simplicity and deep-linking

### Default Sort
**Decision**: Use created DESC (newest first) as default
**Rationale**: Most useful for todo lists where users typically want to see recent tasks
**Alternatives considered**: Title ASC - rejected as less practical for todo apps

### Error Response
**Decision**: Use 422 Unprocessable Entity for invalid query parameters
**Rationale**: Standard HTTP status for validation errors in FastAPI
**Alternatives considered**: 400 Bad Request - rejected as 422 is more specific for validation

## Testing Strategy

### Backend-Focused Tests
- status=all → returns all user tasks (same as no param)
- status=pending → only incomplete tasks
- status=completed → only completed tasks
- sort=title → alphabetical order (A→Z)
- sort=created → newest first
- Combined: status=pending + sort=title → pending tasks sorted by title
- Invalid status=xyz → 422 with detail message
- Invalid sort=xyz → 422
- Ownership: filters/sorts only user's own tasks (cross-user attempt → 403/404)

### Frontend-Focused Tests
- Dropdown changes → URL updates (e.g., ?status=pending&sort=title) → list re-renders correctly
- Page reload with query params → correct filter/sort applied automatically
- No params → defaults (all + newest first)
- Loading state shown during fetch

### Multi-User Tests
- User A applies filter → sees subset; User B applies different filter → sees own subset
- No cross-user data leakage

### Edge Case Tests
- Empty list after filter → show "No tasks" message
- Many tasks → no noticeable delay (thanks to indexes)

## Technical Implementation Details

### Backend Implementation
- Update GET /api/{user_id}/tasks route to accept Query params: status: str | None, sort: str | None
- Use Depends(get_current_user) from Spec 1
- Build query: select(Task).where(Task.user_id == current_user.id)
- If status == "pending": .where(Task.completed == False)
- If status == "completed": .where(Task.completed == True)
- If sort == "title": .order_by(Task.title.asc())
- If sort == "created": .order_by(Task.created_at.desc())
- Execute with session.exec(...) → return results

### Frontend Implementation
- In task list page/component: use useSearchParams() to read/set ?status & ?sort
- Two <select> elements: one for status, one for sort
- onChange → update URL params → trigger re-fetch (useEffect on params change)
- API client: extend getTasks(status?, sort?) to append ?status=...&sort=... to URL
- Use Tailwind for clean, responsive dropdowns

## Integration with Existing Specs
- Leverages JWT authentication from Spec 1
- Builds on CRUD operations from Spec 2
- Maintains user isolation principles
- Updates API documentation in @specs/api/rest-endpoints.md

## Error & Edge Case Handling
- Invalid query parameters return 422 with clear messages
- Ownership validation ensures users only access their own tasks
- Proper error handling for database connection issues
- Validation for task title/description length requirements

## Performance Considerations
- Use existing database indexes (user_id, completed, created_at, title)
- Efficient SQL queries with WHERE and ORDER BY clauses
- No client-side processing of full task lists
- Sub-second response times for filtered/sorted queries

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- ✅ Secure Multi-User Isolation: Implementation will ensure users can only see and modify their own tasks
- ✅ Stateless Authentication: Using JWT tokens for independent verification by frontend and backend
- ✅ Spec-Driven Development: All implementation decisions will be derived from written specifications
- ✅ Consistency Across Stack: Authentication behavior will be identical in development and production
- ✅ Developer Experience: Clear separation of concerns between frontend and backend
- ✅ Strict User Ownership and Data Isolation: Every task belongs exclusively to one user; no cross-user access
- ✅ RESTful Consistency: Following standard HTTP methods and resource-oriented URLs with user_id in path
- ✅ Persistent and Relational Integrity: Using SQLModel ORM with proper foreign key relationships
- ✅ User-Centric Data Presentation: Users can efficiently find and organize their own tasks without seeing other users' data
- ✅ RESTful Query Extensibility: Filtering and sorting implemented as optional query parameters on the list endpoint
- ✅ Performance-Aware Implementation: Using database indexes and efficient queries to support filtering/sorting
- ✅ Authentication Library Standard: Using Better Auth for frontend authentication
- ✅ Token Format Standard: Using JWT with user_id and email in payload
- ✅ Token Transmission Standard: Using Authorization: Bearer <token> header
- ✅ Token Verification Standard: Using same BETTER_AUTH_SECRET on both sides
- ✅ User Matching Standard: Extracting user_id from JWT and enforcing against path parameters
- ✅ Error Handling Standard: Returning 401, 403, 404, 422 for authentication/authorization/validation issues
- ✅ Environment Configuration Standard: Using BETTER_AUTH_SECRET environment variable
- ✅ API Endpoint Standard: Using /api/{user_id}/tasks with standard HTTP methods and query parameters
- ✅ Request Validation Standard: Validating query parameter values with 422 responses for invalid values
- ✅ Ownership Enforcement Standard: Verifying task.user_id == authenticated user_id on every operation
- ✅ Database Schema Standard: Tasks table with id, user_id, title, description, completed, timestamps
- ✅ Indexing Standard: Indexes on tasks.user_id and tasks.completed for efficient filtering
- ✅ Frontend Pattern Standard: Using Tailwind CSS, server components, client components for interactivity
- ✅ Query Parameter Standard: Supporting status ("all" | "pending" | "completed") and sorting ("created" | "title" | "due_date") via query parameters
- ✅ Error Response Standard for Query Parameters: Returning 422 Unprocessable Entity for invalid query parameters
- ✅ No Session-Based Authentication: Using stateless JWT only
- ✅ No Direct Database Access from Frontend: All data accessed through FastAPI
- ✅ No Additional Fields in Tasks Table: Sticking to required fields only
- ✅ Filtering & Sorting Constraints: Applied only to authenticated user's tasks

## Project Structure

### Documentation (this feature)

```text
specs/003-task-filter-sort/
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
│   │   ├── task.py      # Task model with SQLModel and user relationship (from Spec 2)
│   │   └── user.py      # User model (managed by Better Auth)
│   ├── services/
│   │   └── task_service.py # Task business logic with filtering/sorting (enhanced from Spec 2)
│   ├── api/
│   │   ├── auth.py      # Authentication endpoints (from Spec 1)
│   │   └── tasks.py     # Task endpoints with filtering/sorting support (enhanced from Spec 2)
│   ├── dependencies/
│   │   └── auth.py      # JWT verification dependency (from Spec 1)
│   └── main.py          # FastAPI app entry point
└── tests/
    ├── unit/
    ├── integration/
    └── contract/

frontend/
├── src/
│   ├── components/
│   │   ├── TaskList.tsx # Component to display list of tasks with filter/sort controls
│   │   ├── TaskFilterControls.tsx # Component for filter/sort UI controls
│   │   ├── TaskForm.tsx # Component for creating/updating tasks (from Spec 2)
│   │   └── TaskItem.tsx # Component for individual task display/edit (from Spec 2)
│   ├── pages/
│   ├── lib/
│   │   └── api.ts       # API client with JWT token attachment and query params (enhanced from Spec 2)
│   └── contexts/
│       └── auth.tsx     # Authentication context (from Spec 1)
├── app/
│   ├── tasks/
│   │   ├── page.tsx     # Main tasks page with filter/sort controls (enhanced from Spec 2)
│   │   └── [id]/
│   │       └── page.tsx # Individual task page (from Spec 2)
│   └── globals.css      # Global styles with Tailwind directives
└── tests/
    ├── unit/
    └── integration/

specs/
└── 003-task-filter-sort/ # This feature's specifications
```

**Structure Decision**: Web application with separate frontend (Next.js) and backend (FastAPI) following the monorepo structure. The frontend handles task management UI with responsive Tailwind CSS components and filter/sort controls, while the backend provides secure API endpoints that support query parameters for filtering and sorting with user ownership enforcement through JWT verification and SQLModel database operations.

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| [N/A] | [No violations identified] | [All constitutional principles followed] |

## PROMPT_TEXT

```
$ARGUMENTS
```

## RESPONSE_TEXT

The implementation planning workflow has been executed successfully. The following design artifacts have been generated:

1. Implementation plan (plan.md) - Complete
2. Research findings (research.md) - Complete
3. Data model (data-model.md) - Complete
4. Quickstart guide (quickstart.md) - Complete
5. API contracts (contracts/) - Complete
6. Implementation tasks (tasks.md) - Complete

The plan includes all necessary technical context, architecture sketches, key decisions, testing strategies, and implementation details for the task filtering and sorting feature. The constitution check confirms all requirements are met, and the project structure is clearly defined.

The generated tasks are organized in phases with clear dependencies and parallelization opportunities, following the user stories from the specification. Each task includes specific file paths and implementation details to guide the development process.