---
id: 2
title: task-filter-sort-tasks-generation
stage: tasks
date: 2026-01-26
model: Qwen Code
feature: 003-task-filter-sort
branch: 003-task-filter-sort
surface: agent
command: sp.tasks
labels: ["task", "filtering", "sorting", "api", "frontend"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - specs/003-task-filter-sort/tasks.md
tests: []
---

# Tasks: Task Filtering and Sorting

**Input**: Design documents from `/specs/003-task-filter-sort/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- **Web app**: `backend/src/`, `frontend/src/`
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- Paths shown below assume single project - adjust based on plan.md structure

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [ ] T001 [P] Update backend dependencies to ensure SQLModel filtering capabilities in backend/requirements.txt
- [ ] T002 [P] Update frontend dependencies to support query parameter handling in frontend/package.json
- [ ] T003 Create backend/src/services/task_service.py with filtering/sorting logic
- [ ] T004 Create frontend/src/components/TaskFilterControls.tsx component
- [ ] T005 Update API client with query parameter support in frontend/src/lib/api.ts

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [ ] T006 [P] Enhance Task model with filtering capabilities in backend/src/models/task.py
- [ ] T007 [P] Update GET /api/{user_id}/tasks endpoint to accept query parameters in backend/src/api/tasks.py
- [ ] T008 Implement query parameter validation in backend/src/api/tasks.py
- [ ] T009 Create SQL query builder with filter/sort logic in backend/src/services/task_service.py
- [ ] T010 Update database indexes for efficient filtering/sorting in backend/migrations/

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Filter Tasks by Status (Priority: P1) 🎯 MVP

**Goal**: Enable users to filter their tasks by completion status (all, pending, completed)

**Independent Test**: Can be fully tested by logging in as a user with mixed pending and completed tasks, selecting each filter option (All, Pending, Completed), and verifying that the displayed list matches the selected filter criteria.

### Implementation for User Story 1

- [ ] T011 [P] [US1] Create status filter dropdown UI in frontend/src/components/TaskFilterControls.tsx
- [ ] T012 [P] [US1] Implement status filtering logic in backend/src/services/task_service.py
- [ ] T013 [US1] Update task list endpoint with status filtering in backend/src/api/tasks.py
- [ ] T014 [US1] Connect frontend filter UI to API calls in frontend/app/tasks/page.tsx
- [ ] T015 [US1] Test status filtering functionality with valid inputs

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Sort Tasks by Various Criteria (Priority: P1)

**Goal**: Allow users to sort their tasks by creation date or title in different orders

**Independent Test**: Can be fully tested by logging in as a user with multiple tasks, selecting each sort option (Newest first, Oldest first, Title A-Z, Title Z-A), and verifying that the displayed list is correctly ordered according to the selected criteria.

### Implementation for User Story 2

- [ ] T016 [P] [US2] Create sort order dropdown UI in frontend/src/components/TaskFilterControls.tsx
- [ ] T017 [P] [US2] Implement sorting logic in backend/src/services/task_service.py
- [ ] T018 [US2] Update task list endpoint with sorting capability in backend/src/api/tasks.py
- [ ] T019 [US2] Connect frontend sort UI to API calls in frontend/app/tasks/page.tsx
- [ ] T020 [US2] Test sorting functionality with different criteria

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Combined Filter and Sort (Priority: P2)

**Goal**: Allow users to combine filtering and sorting simultaneously (e.g., show only pending tasks sorted by title)

**Independent Test**: Can be fully tested by logging in as a user with mixed pending and completed tasks, selecting a filter option (e.g., "Pending"), then selecting a sort option (e.g., "Title A-Z"), and verifying that the results match both criteria.

### Implementation for User Story 3

- [ ] T021 [US3] Update backend to handle combined filter and sort parameters in backend/src/api/tasks.py
- [ ] T022 [US3] Test combined filtering and sorting functionality
- [ ] T023 [US3] Update frontend to handle combined filter and sort parameters in frontend/app/tasks/page.tsx
- [ ] T024 [US3] Test combined filter and sort user experience

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] T025 [P] Add error handling for invalid query parameters in backend/src/api/tasks.py
- [ ] T026 [P] Add loading states to frontend during filter/sort operations in frontend/src/components/TaskList.tsx
- [ ] T027 Add validation to prevent SQL injection in filter/sort queries in backend/src/services/task_service.py
- [ ] T028 Update API documentation with new query parameters in specs/api/rest-endpoints.md
- [ ] T029 [OPTIONAL] Add performance monitoring for filtered/sorted queries in backend/src/api/tasks.py (optional/nice-to-have)
- [ ] T030 Run multi-user testing to verify complete user isolation with filtering/sorting

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - Depends on US1 and US2 functionality

### Within Each User Story

- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all components for User Story 1 together:
Task: "Create status filter dropdown UI in frontend/src/components/TaskFilterControls.tsx"
Task: "Implement status filtering logic in backend/src/services/task_service.py"
Task: "Update task list endpoint with status filtering in backend/src/api/tasks.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence

## PROMPT_TEXT

```
$ARGUMENTS
```

## RESPONSE_TEXT

The tasks.md file has been successfully generated for the task filtering and sorting feature. The tasks are organized in phases following the user stories from the specification:

1. Total task count: 30 tasks
2. Task count per user story:
   - Setup phase: 5 tasks
   - Foundational phase: 5 tasks
   - User Story 1 (Filter Tasks): 5 tasks
   - User Story 2 (Sort Tasks): 5 tasks
   - User Story 3 (Combined Filter and Sort): 4 tasks
   - Polish phase: 6 tasks
3. Parallel opportunities identified: Multiple tasks in Setup, Foundational, and User Story phases are marked with [P] to indicate they can run in parallel
4. Independent test criteria for each story are clearly defined in the phase introductions
5. Suggested MVP scope: User Story 1 (Filter Tasks by Status) which represents the core functionality

All tasks follow the required checklist format with checkboxes, task IDs, story labels where appropriate, and specific file paths. The dependency structure ensures that foundational work is completed before user story implementation begins.