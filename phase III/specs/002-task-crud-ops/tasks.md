# Tasks: Task CRUD Operations

**Input**: Design documents from `/specs/002-task-crud-ops/`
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

- [X] T001 [P] Install SQLModel dependency in backend requirements.txt
- [X] T002 [P] Install Tailwind CSS dependencies in frontend package.json
- [X] T003 Create backend/src/models directory structure per plan
- [X] T004 Create backend/src/services directory structure per plan
- [X] T005 Create backend/src/api directory structure per plan
- [X] T006 Create frontend/src/components directory structure per plan
- [X] T007 Create frontend/app/tasks directory structure per plan

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T008 Implement Task SQLModel class in backend/src/models/task.py
- [X] T009 Implement TaskService in backend/src/services/task_service.py
- [X] T010 Extend API client with task methods in frontend/src/lib/api.ts
- [X] T011 Create database migration for tasks table in backend/migrations/
- [X] T012 Setup database connection in backend/src/main.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Create and Manage Personal Tasks (Priority: P1) 🎯 MVP

**Goal**: Enable users to create, view, update, and delete their personal tasks with proper validation

**Independent Test**: Can be fully tested by logging in as a user, creating tasks, viewing them in the list, updating their status, and deleting them. The test verifies that all CRUD operations work for the authenticated user's own tasks.

### Implementation for User Story 1

- [X] T013 [P] [US1] Create TaskList component in frontend/src/components/TaskList.tsx
- [X] T014 [P] [US1] Create TaskForm component in frontend/src/components/TaskForm.tsx
- [X] T015 [P] [US1] Create TaskItem component in frontend/src/components/TaskItem.tsx
- [X] T016 [US1] Implement POST /api/{user_id}/tasks endpoint in backend/src/api/tasks.py
- [X] T017 [US1] Implement GET /api/{user_id}/tasks endpoint in backend/src/api/tasks.py
- [X] T018 [US1] Implement GET /api/{user_id}/tasks/{id} endpoint in backend/src/api/tasks.py
- [X] T019 [US1] Implement PUT /api/{user_id}/tasks/{id} endpoint in backend/src/api/tasks.py
- [X] T020 [US1] Implement DELETE /api/{user_id}/tasks/{id} endpoint in backend/src/api/tasks.py
- [X] T021 [US1] Implement PATCH /api/{user_id}/tasks/{id}/complete endpoint in backend/src/api/tasks.py
- [X] T022 [US1] Create main tasks page in frontend/app/tasks/page.tsx
- [X] T023 [US1] Create individual task page in frontend/app/tasks/[id]/page.tsx
- [ ] T024 [US1] Add Tailwind CSS styling to task components
- [ ] T025 [US1] Test user story 1 functionality with valid inputs

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Secure Task Isolation (Priority: P1)

**Goal**: Ensure logged-in users can only access and modify their own tasks, preventing cross-user data access

**Independent Test**: Can be tested by having two users create tasks, then attempting to access the other user's tasks through direct API calls or by manipulating the UI. The test verifies that users cannot access or modify tasks that don't belong to them.

### Implementation for User Story 2

- [ ] T026 [US2] Implement ownership validation in all task endpoints in backend/src/api/tasks.py
- [ ] T027 [US2] Add 403 Forbidden responses for ownership mismatches in backend/src/api/tasks.py
- [ ] T028 [US2] Test ownership enforcement with different user accounts
- [ ] T029 [US2] Verify that users cannot access other users' tasks via API
- [ ] T030 [US2] Verify that users cannot modify other users' tasks via API
- [ ] T031 [US2] Verify that users cannot delete other users' tasks via API

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Responsive Task Management UI (Priority: P2)

**Goal**: Provide a responsive UI that works well on different screen sizes and devices

**Independent Test**: Can be tested by accessing the task management interface on different screen sizes (mobile, tablet, desktop) and verifying that the layout adapts appropriately and all functionality remains accessible.

### Implementation for User Story 3

- [X] T032 [US3] Implement responsive design for TaskList component using Tailwind CSS
- [X] T033 [US3] Implement responsive design for TaskForm component using Tailwind CSS
- [X] T034 [US3] Implement responsive design for TaskItem component using Tailwind CSS
- [ ] T035 [US3] Test UI responsiveness on different screen sizes
- [ ] T036 [US3] Optimize touch interactions for mobile devices
- [ ] T037 [US3] Test user experience across different device sizes

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] T038 [P] Add comprehensive error handling to all task endpoints in backend/src/api/tasks.py
- [ ] T039 [P] Add input validation to all task endpoints based on data model requirements
- [ ] T040 [P] Add logging to task operations in backend/src/api/tasks.py
- [ ] T041 [P] Update documentation in specs/features/task-crud.md with implementation details
- [ ] T042 [P] Add unit tests for backend task operations in backend/tests/unit/
- [ ] T043 [P] Add integration tests for frontend components in frontend/tests/integration/
- [ ] T044 Run end-to-end testing to verify complete user isolation
- [ ] T045 Update backend/CLAUDE.md with SQLModel + ownership patterns
- [ ] T046 Update frontend/CLAUDE.md with component & API client patterns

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
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - Depends on US1 endpoints being implemented
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - Depends on US1 components being implemented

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
Task: "Create TaskList component in frontend/src/components/TaskList.tsx"
Task: "Create TaskForm component in frontend/src/components/TaskForm.tsx"
Task: "Create TaskItem component in frontend/src/components/TaskItem.tsx"
Task: "Create main tasks page in frontend/app/tasks/page.tsx"
Task: "Create individual task page in frontend/app/tasks/[id]/page.tsx"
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