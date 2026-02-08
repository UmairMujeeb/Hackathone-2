---
id: "15"
title: "plan-task-filter-sort-feature-complete"
stage: "plan"
date_iso: "2026-01-20"
surface: "agent"
model: "Qwen"
feature: "task-filter-sort"
branch: "003-task-filter-sort"
user: "user"
command: "/sp.plan"
labels: ["plan", "task-management", "filtering", "sorting", "security"]
spec: "../spec.md"
ticket: "null"
adr: "null"
pr: "null"
files_yaml:
  - "specs/003-task-filter-sort/plan.md"
  - "specs/003-task-filter-sort/research.md"
  - "specs/003-task-filter-sort/data-model.md"
  - "specs/003-task-filter-sort/quickstart.md"
  - "specs/003-task-filter-sort/contracts/api-contract.md"
  - "specs/003-task-filter-sort/checklists/requirements.md"
tests_yaml: []
links:
  spec: "../spec.md"
  ticket: null
  adr: null
  pr: null
---

# Implementation Plan for Task Filtering and Sorting Feature

## Original Prompt

Create:
- High-level architecture sketch (text-based diagram) showing: Frontend (task list page with filter/sort UI controls) → API client with query params → FastAPI GET /api/{user_id}/tasks → SQLModel query with .where() for status + .order_by() for sort → filtered/sorted results from Neon PostgreSQL
- Section structure for the final spec/plan document in @specs/features/task-filtering.md (or equivalent):
  1. Overview & User Value
  2. Query Parameter Definitions & Validation
  3. Backend Query Logic & Optimization
  4. Frontend UI Controls & State Management
  5. Integration with Existing Specs (Auth + CRUD)
  6. Error & Edge Case Handling
  7. Performance Considerations
  8. Implementation Task Breakdown
- Research approach: Concurrent – reference FastAPI query param patterns, SQLModel filtering/sorting docs, Next.js URLSearchParams usage; minimal new research needed since built on Spec 2
- Quality validation: Cross-check every feature against constitution success criteria + acceptance criteria from previous specify; verify no performance regression and full user isolation

Decisions needing documentation (list important choices with options and tradeoffs):
- Query parameter style: status=pending vs status=completed vs status=incomplete — choose "pending" | "completed" | "all" (clear, matches common todo apps) vs boolean true/false (less readable)
- Sort direction handling: Implicit (created/due_date = descending, title = ascending) vs explicit ?sort=created_desc — choose implicit defaults (simpler API, sufficient for phase 2) vs explicit (more flexible but increases complexity)
- Due date sort behavior if field not yet added: Return 400 Bad Request vs ignore & log vs fallback to created — choose document as "future" and return 400 if requested (prevents silent failure)
- Frontend filter/sort state: URL query params only vs URL + local state vs full client-side filtering — choose URL query params (shareable links, bookmarkable, server authoritative) vs local state (faster but no deep linking)
- Default sort: created DESC (newest first) vs title ASC — choose created DESC (most useful for todo lists)
- Error response for invalid param: 400 vs 422 — choose 422 Unprocessable Entity (standard for validation errors in FastAPI)

Testing strategy (validation checks based on acceptance criteria):
- Backend-focused:
  - status=all → returns all user tasks (same as no param)
  - status=pending → only !completed tasks
  - status=completed → only completed tasks
  - sort=title → alphabetical order (A→Z)
  - sort=created → newest first
  - Combined: status=pending + sort=title → pending tasks sorted by title
  - Invalid status=xyz → 422 with detail message
  - Invalid sort=xyz → 422
  - Ownership: filters/sorts only user's own tasks (cross-user attempt → 403/404 from Spec 1)
- Frontend-focused:
  - Dropdown changes → URL updates (e.g., ?status=pending&sort=title) → list re-renders correctly
  - Page reload with query params → correct filter/sort applied automatically
  - No params → defaults (all + newest first)
  - Loading state shown during fetch
- Manual multi-user: User A applies filter → sees subset; User B applies different filter → sees own subset
- Edge cases: Empty list after filter → show "No tasks" message; many tasks → no noticeable delay (thanks to indexes)

Technical details:
- Follow spec-driven workflow: All Claude Code tasks reference sections in @specs/features/task-filtering.md
- Backend:
  - Update GET /api/{user_id}/tasks route to accept Query params: status: str | None, sort: str | None
  - Use Depends(get_current_user) from Spec 1
  - Build query: select(Task).where(Task.user_id == current_user.id)
  - If status == "pending": .where(Task.completed == False)
  - If status == "completed": .where(Task.completed == True)
  - If sort == "title": .order_by(Task.title.asc())
  - If sort == "created": .order_by(Task.created_at.desc())
  - If sort == "due_date" and field exists: .order_by(Task.due_date.desc())
  - Execute with session.exec(...) → return results
- Frontend:
  - In task list page/component: use useSearchParams() or URLSearchParams to read/set ?status & ?sort
  - Two <select> elements: one for status, one for sort
  - onChange → update URL params → trigger re-fetch (useEffect on params change)
  - API client: extend getTasks(status?, sort?) to append ?status=...&sort=... to URL
  - Use Tailwind for clean, responsive dropdowns
- Align with monorepo:
  - Update @specs/api/rest-endpoints.md: document query params, valid values, defaults
  - Update frontend/CLAUDE.md if new client-side URL handling pattern added
  - Keep database indexes from Spec 2 (user_id, completed, created_at, title)
- Task breakdown example:
  - "Update REST spec with query params for GET /api/tasks"
  - "Add status & sort Query params to FastAPI route"
  - "Implement filtered/sorted SQLModel query logic"
  - "Create filter/sort dropdown components in frontend"
  - "Hook UI changes to URL params and API re-fetch"

## Response Summary

Created a comprehensive implementation plan for the Task Filtering and Sorting feature. The plan includes:

- Technical context with language versions, dependencies, and constraints
- Architecture sketch showing frontend → API client → backend → database flow
- Constitution check ensuring all principles are followed
- Project structure outlining frontend and backend components
- Research findings with key decisions documented
- Data model defining Task entity with filtering and sorting capabilities
- API contracts specifying endpoints with query parameters
- Quickstart guide for setting up and using the filtering and sorting functionality
- Special handling section for due_date field when it doesn't exist yet

The plan addresses all requirements from the original prompt, including the architecture sketch, section structure, research approach, and quality validation. Key decisions were made regarding query parameter style, sort direction handling, due date behavior, frontend state management, default sort, and error responses.

## Outcome

The implementation plan is complete and ready for the next phase. It provides a clear roadmap for implementing the Task Filtering and Sorting feature with proper security measures and performance considerations. The plan includes all necessary documentation, contracts, and guidelines for development.