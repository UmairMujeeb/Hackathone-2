# Tasks: Better Auth JWT Integration

**Input**: Design documents from `/specs/001-better-auth-jwt/`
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

- [X] T001 Create backend project structure per implementation plan in backend/src/
- [X] T002 Create frontend project structure per implementation plan in frontend/src/
- [X] T003 [P] Install Better Auth dependency in frontend package.json
- [X] T004 [P] Install FastAPI and PyJWT dependencies in backend requirements.txt
- [X] T005 [P] Configure BETTER_AUTH_SECRET environment variable in both frontend and backend

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T006 [P] Implement JWT verification dependency in backend/src/dependencies/auth.py
- [X] T007 [P] Create Task model in backend/src/models/task.py
- [X] T008 Create API client with JWT attachment in frontend/src/lib/api.ts
- [X] T009 Setup Better Auth configuration in frontend/pages/api/auth/[...nextauth].ts
- [X] T010 Configure BETTER_AUTH_SECRET in both frontend and backend environments

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Secure User Registration and Login (Priority: P1) 🎯 MVP

**Goal**: Enable users to register and login with email/password, receive JWT tokens, and authenticate API requests

**Independent Test**: Register a new user, log in, verify JWT token is received and can be used for authenticated requests

### Implementation for User Story 1

- [X] T011 [P] [US1] Implement user registration endpoint in backend/src/api/auth.py
- [X] T012 [P] [US1] Implement user login endpoint in backend/src/api/auth.py
- [X] T013 [US1] Implement JWT token retrieval endpoint in backend/src/api/auth.py
- [ ] T014 [US1] Update Better Auth config to support JWT issuance in frontend/pages/api/auth/[...nextauth].ts
- [ ] T015 [US1] Test user registration and login flow with JWT token issuance

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Secure Task Operations (Priority: P1)

**Goal**: Allow authenticated users to perform CRUD operations on their tasks with proper user isolation

**Independent Test**: Create multiple users, have each create tasks, verify each user can only access their own tasks

### Implementation for User Story 2

- [X] T016 [P] [US2] Implement task creation endpoint in backend/src/api/tasks.py
- [X] T017 [P] [US2] Implement task retrieval endpoint in backend/src/api/tasks.py
- [X] T018 [P] [US2] Implement task update endpoint in backend/src/api/tasks.py
- [X] T019 [P] [US2] Implement task deletion endpoint in backend/src/api/tasks.py
- [X] T020 [US2] Implement user_id validation in all task endpoints to ensure user isolation
- [ ] T021 [US2] Test task CRUD operations with proper user isolation

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Automatic Token Management (Priority: P2)

**Goal**: Automatically attach JWT tokens to all frontend API requests without manual intervention

**Independent Test**: After login, verify all API calls automatically include Authorization header with JWT token

### Implementation for User Story 3

- [X] T022 [US3] Enhance API client to automatically retrieve JWT from Better Auth session in frontend/src/lib/api.ts
- [X] T023 [US3] Update API client to automatically attach Authorization: Bearer <token> header in frontend/src/lib/api.ts
- [X] T024 [US3] Handle expired/invalid token responses with proper error handling in frontend/src/lib/api.ts
- [ ] T025 [US3] Test automatic token management across all API calls

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T026 [P] Update documentation in specs/features/authentication.md with complete flow
- [X] T027 [P] Add error handling for JWT verification failures in backend/src/dependencies/auth.py
- [X] T028 [P] Implement proper logging for authentication events in backend/src/api/auth.py
- [X] T029 [P] Add validation for JWT payload in backend/src/dependencies/auth.py
- [ ] T030 Run end-to-end testing to verify complete user isolation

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
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - Depends on US1 for authentication
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - Depends on US1 for token retrieval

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
Task: "Implement user registration endpoint in backend/src/api/auth.py"
Task: "Implement user login endpoint in backend/src/api/auth.py"
Task: "Implement JWT token retrieval endpoint in backend/src/api/auth.py"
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