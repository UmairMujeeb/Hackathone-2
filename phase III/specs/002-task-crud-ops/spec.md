# Feature Specification: Task CRUD Operations

**Feature Branch**: `002-task-crud-ops`
**Created**: 2026-01-20
**Status**: Draft
**Input**: User description: "Task CRUD Operations for Hackathon Phase 2 Todo Full-Stack Web App Target audience: Claude Code (AI coding agent) + human reviewers / hackathon judges evaluating spec-driven implementation quality, correctness, and multi-user isolation Focus: - Implement full Create, Read, Update, Delete, and Toggle Complete operations for tasks - Associate every task with the authenticated user (via JWT user_id from Spec 1) - Expose RESTful API endpoints under /api/{user_id}/tasks (and sub-routes) that enforce ownership filtering - Provide responsive frontend UI in Next.js to list, create, edit, delete, and mark tasks as complete - Store tasks persistently in Neon Serverless PostgreSQL using SQLModel ORM Success criteria: - All 6 API endpoints work as specified: - GET /api/{user_id}/tasks → list user's tasks - POST /api/{user_id}/tasks → create task (title required, description optional) - GET /api/{user_id}/tasks/{id} → get single task details (only if owned) - PUT /api/{user_id}/tasks/{id} → update task - DELETE /api/{user_id}/tasks/{id} → delete task - PATCH /api/{user_id}/tasks/{id}/complete → toggle completed status - Backend enforces: task.user_id == authenticated user_id (from JWT); returns 403/404 on mismatch or not found - Frontend: Responsive task list + forms using Tailwind CSS; uses API client to call endpoints with JWT attached (from Spec 1) - Database: tasks table has id (int PK), user_id (str FK to users.id), title (str not null), description (text nullable), completed (bool default false), created_at/updated_at (timestamps) - End-to-end: Logged-in user can CRUD their own tasks; cannot access/modify another user's tasks - Spec file @specs/features/task-crud.md documents: user stories, acceptance criteria per operation, API request/response shapes (using Pydantic-like descriptions), frontend component overview - No data leakage across users; all operations filtered by authenticated user Constraints: - All API requests require valid JWT (handled by middleware from Spec 1); 401 if missing/invalid - Use SQLModel for models and queries (no raw SQL unless necessary) - Task validation: title 1-200 chars, description max 1000 chars - No pagination/sorting/filtering in this spec (deferred to Spec 3) - Monorepo respected: backend/routes/tasks.py or similar for endpoints, frontend/app/tasks/page.tsx or components for UI - Phase: phase2-web (includes task-crud feature) - Implementation via spec-driven workflow: only tasks derived from @specs/features/task-crud.md - Length: concise spec (800-1500 words in resulting markdown) Not building: - Task filtering by status or sorting (e.g., query params for status=all/pending/completed, sort=created/title) → that's Spec 3 - Due dates, priorities, categories, or subtasks - Bulk operations (delete multiple, complete multiple) - Search functionality - Advanced UI features (drag-and-drop, real-time sync, dark mode toggles) - Chatbot integration (phase 3) - Custom error pages beyond HTTP exceptions (401/403/404 JSON responses sufficient) - Client-side caching or offline support"

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Create and Manage Personal Tasks (Priority: P1)

A logged-in user wants to create, view, update, and delete their personal tasks. The user should be able to add new tasks with titles and optional descriptions, mark tasks as complete/incomplete, and remove tasks they no longer need.

**Why this priority**: This is the core functionality of the todo application. Without the ability to manage tasks, the application has no value to users.

**Independent Test**: Can be fully tested by logging in as a user, creating tasks, viewing them in the list, updating their status, and deleting them. The test verifies that all CRUD operations work for the authenticated user's own tasks.

**Acceptance Scenarios**:

1. **Given** a user is logged in and on the task management page, **When** they submit a new task with a valid title, **Then** the task appears in their task list with a "not completed" status
2. **Given** a user has tasks in their list, **When** they click to view details of a specific task, **Then** they see the full task information including title, description, and completion status
3. **Given** a user has an existing task, **When** they update the task details, **Then** the changes are saved and reflected in the task list
4. **Given** a user has tasks in their list, **When** they mark a task as complete, **Then** the task status updates to completed in the interface
5. **Given** a user has tasks in their list, **When** they delete a task, **Then** the task is removed from their list

---

### User Story 2 - Secure Task Isolation (Priority: P1)

A logged-in user should only be able to access and modify their own tasks. They should not be able to view, edit, or delete tasks belonging to other users, even if they somehow obtain the task ID.

**Why this priority**: Security and privacy are critical. Users must trust that their personal task data is isolated from other users. This prevents data leakage and maintains user confidence.

**Independent Test**: Can be tested by having two users create tasks, then attempting to access the other user's tasks through direct API calls or by manipulating the UI. The test verifies that users cannot access or modify tasks that don't belong to them.

**Acceptance Scenarios**:

1. **Given** User A has created tasks and User B is logged in, **When** User B attempts to access User A's task via API, **Then** the request is denied with a 403 or 404 response
2. **Given** User A has created tasks and User B is logged in, **When** User B attempts to update User A's task, **Then** the request is denied with a 403 or 404 response
3. **Given** User A has created tasks and User B is logged in, **When** User B attempts to delete User A's task, **Then** the request is denied with a 403 or 404 response

---

### User Story 3 - Responsive Task Management UI (Priority: P2)

A user accesses the task management interface from various devices and screen sizes. The UI should be responsive and provide an optimal experience regardless of the device being used.

**Why this priority**: Modern users expect applications to work well on all their devices. A responsive UI increases accessibility and user satisfaction.

**Independent Test**: Can be tested by accessing the task management interface on different screen sizes (mobile, tablet, desktop) and verifying that the layout adapts appropriately and all functionality remains accessible.

**Acceptance Scenarios**:

1. **Given** a user accesses the task list on a mobile device, **When** they interact with the interface, **Then** the elements are appropriately sized for touch interaction
2. **Given** a user accesses the task list on a desktop browser, **When** they interact with the interface, **Then** the elements are appropriately sized for mouse interaction
3. **Given** a user resizes their browser window, **When** they interact with the interface, **Then** the layout adjusts smoothly to the new dimensions

---

### Edge Cases

- What happens when a user tries to create a task with an empty title?
- How does the system handle very long task descriptions (over 1000 characters)?
- What occurs when a user attempts to access a task that doesn't exist?
- How does the system behave when a user's JWT token expires during a task operation?
- What happens when the database is temporarily unavailable during a task operation?

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST allow authenticated users to create tasks with a required title (1-200 characters) and optional description (max 1000 characters)
- **FR-002**: System MUST allow authenticated users to retrieve a list of their own tasks
- **FR-003**: System MUST allow authenticated users to retrieve details of a specific task they own
- **FR-004**: System MUST allow authenticated users to update their own tasks (title, description, completion status)
- **FR-005**: System MUST allow authenticated users to delete their own tasks
- **FR-006**: System MUST allow authenticated users to toggle the completion status of their own tasks
- **FR-007**: System MUST enforce user ownership by validating that task.user_id matches the authenticated user_id from JWT
- **FR-008**: System MUST return 403 Forbidden or 404 Not Found when users attempt to access tasks they don't own
- **FR-009**: System MUST return 401 Unauthorized for all API requests without valid JWT tokens
- **FR-010**: System MUST store tasks persistently in Neon Serverless PostgreSQL database
- **FR-011**: System MUST use SQLModel ORM for database operations (no raw SQL unless necessary)
- **FR-012**: System MUST provide a responsive UI using Tailwind CSS for task management
- **FR-013**: System MUST validate task title length between 1-200 characters
- **FR-014**: System MUST validate task description length up to 1000 characters
- **FR-015**: System MUST associate each task with the authenticated user via user_id

### Key Entities

- **Task**: Represents a user's task with properties: id (string), title (string, 1-200 chars, required), description (string, optional, max 1000 chars), completed (boolean, default false), user_id (string, foreign key to user), created_at (timestamp), updated_at (timestamp)

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Users can successfully create tasks with valid titles and descriptions through the UI and API
- **SC-002**: Users can retrieve their complete list of tasks through the API and UI
- **SC-003**: Users can retrieve individual task details through the API and UI
- **SC-004**: Users can update their tasks' information and completion status through the API and UI
- **SC-005**: Users can delete their tasks through the API and UI
- **SC-006**: Users can toggle task completion status through the API and UI
- **SC-007**: 100% of requests for other users' tasks return 403 or 404 responses
- **SC-008**: 100% of requests without valid JWT tokens return 401 responses
- **SC-009**: All task data persists correctly in the Neon Serverless PostgreSQL database
- **SC-010**: The UI is responsive and usable across mobile, tablet, and desktop devices
- **SC-011**: Task validation correctly rejects titles outside the 1-200 character range
- **SC-012**: Task validation correctly rejects descriptions longer than 1000 characters