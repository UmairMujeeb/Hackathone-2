# Feature Specification: Task Filtering and Sorting

**Feature Branch**: `003-task-filter-sort`
**Created**: 2026-01-20
**Status**: Draft
**Input**: User description: "Task Filtering and Sorting for Hackathon Phase 2 Todo Full-Stack Web App Target audience: Claude Code (AI coding agent) + human reviewers / hackathon judges evaluating spec-driven development quality, usability improvements, and continued multi-user isolation Focus: - Extend the existing task list endpoint (GET /api/{user_id}/tasks) to support server-side filtering by completion status and sorting by key fields - Add intuitive UI controls in the Next.js frontend task list page to let users select filter and sort options - Maintain strict user data isolation (only operate on the authenticated user's tasks via JWT from Spec 1) - Ensure changes are performant, RESTful, and fully integrated with existing CRUD (Spec 2) and auth (Spec 1) Success criteria: - API supports query parameters on GET /api/{user_id}/tasks: - status=all|pending|completed (default: all) → filters tasks.completed accordingly - sort=created|title|due_date (default: created, descending for dates, ascending for title) - Backend correctly applies both filter and sort (combined), always restricted to authenticated user_id - Invalid query values (e.g., status=invalid) return 422 with clear JSON error detail - Frontend task list page includes: - Dropdown/select for status filter (All / Pending / Completed) - Dropdown/select for sort order (Newest first / Oldest first / Title A-Z / Title Z-A / Due date) - Changes trigger re-fetch with updated query params → list updates without full page reload - Filtering + sorting work in combination (e.g., show only pending tasks sorted by title) - UI remains responsive (Tailwind CSS); shows loading state during fetch - No regression in basic list view (when no params = all tasks, default sort) - Spec file @specs/features/task-filtering.md (or similar) documents: - Query parameter definitions & valid values - Backend query logic examples - Frontend component structure & state handling - Acceptance criteria per filter/sort combination - End-to-end: User changes filter/sort → sees correct subset/order of their own tasks only Constraints: - All operations require valid JWT (401 handled by Spec 1 middleware) - Filtering & sorting are server-side only (no client-side post-processing of full list) - No pagination or infinite scroll in this spec - No new database fields required (if due_date not present, sort=due_date can return 400 or be ignored/documented as future) - Use existing indexes (user_id, completed, created_at, title) for query efficiency - Frontend: Use simple state (useState + useEffect) or existing fetch pattern; no new heavy state management libs - Monorepo respected: Update @specs/api/rest-endpoints.md (add query params to list endpoint), frontend components in /app/tasks or similar - Phase: phase2-web (extends task-crud feature) - Implementation via spec-driven workflow: only tasks derived from this specify output - Length: concise spec (800-1500 words in resulting markdown) Not building: - Advanced filters (search by title/description, priority, categories, tags) - Custom sort directions beyond defaults (e.g., no explicit asc/desc param yet) - Pagination, limit, offset, or infinite loading - Real-time updates / websockets when tasks change - Due date field implementation (only support sort if field exists later) - Drag-and-drop reordering or manual sort persistence - Analytics / task statistics (e.g., % completed) - Chatbot integration (phase 3) - Client-side caching beyond browser defaults"

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Filter Tasks by Completion Status (Priority: P1)

A user wants to see only their pending tasks, completed tasks, or all tasks. They should be able to select a filter option from a dropdown menu and see the task list update immediately to show only the matching tasks.

**Why this priority**: This is the most common way users organize their tasks. Being able to quickly see what needs to be done (pending) or what has been completed is essential for productivity.

**Independent Test**: Can be fully tested by logging in as a user with mixed pending and completed tasks, selecting each filter option (All, Pending, Completed), and verifying that the displayed list matches the selected filter criteria.

**Acceptance Scenarios**:

1. **Given** a user has both pending and completed tasks, **When** they select "Pending" from the status filter dropdown, **Then** only pending tasks are displayed in the list
2. **Given** a user has both pending and completed tasks, **When** they select "Completed" from the status filter dropdown, **Then** only completed tasks are displayed in the list
3. **Given** a user has both pending and completed tasks, **When** they select "All" from the status filter dropdown, **Then** all tasks are displayed in the list
4. **Given** a user has tasks and selects a filter, **When** they change the filter, **Then** the list updates to show the new filtered results without a full page reload

---

### User Story 2 - Sort Tasks by Various Criteria (Priority: P1)

A user wants to organize their tasks in different ways, such as by creation date (newest first), by title alphabetically, or by due date. They should be able to select a sort option from a dropdown menu and see the task list reorder immediately.

**Why this priority**: Different users prefer different ways to organize their tasks. Some prefer to see the newest tasks first, others prefer alphabetical order, and some want to prioritize by due date.

**Independent Test**: Can be fully tested by logging in as a user with multiple tasks, selecting each sort option (Newest first, Oldest first, Title A-Z, Title Z-A), and verifying that the displayed list is correctly ordered according to the selected criteria.

**Acceptance Scenarios**:

1. **Given** a user has multiple tasks with different creation dates, **When** they select "Newest first" from the sort dropdown, **Then** tasks are displayed in descending order by creation date
2. **Given** a user has multiple tasks with different titles, **When** they select "Title A-Z" from the sort dropdown, **Then** tasks are displayed in ascending alphabetical order by title
3. **Given** a user has multiple tasks with different titles, **When** they select "Title Z-A" from the sort dropdown, **Then** tasks are displayed in descending alphabetical order by title
4. **Given** a user has tasks and selects a sort option, **When** they change the sort option, **Then** the list reorders according to the new criteria without a full page reload

---

### User Story 3 - Combined Filter and Sort (Priority: P2)

A user wants to both filter and sort their tasks simultaneously. For example, they might want to see only their pending tasks sorted by title alphabetically.

**Why this priority**: Power users often need to combine filtering and sorting to find specific tasks efficiently. This provides more sophisticated organization capabilities.

**Independent Test**: Can be fully tested by logging in as a user with mixed pending and completed tasks, selecting a filter option (e.g., "Pending"), then selecting a sort option (e.g., "Title A-Z"), and verifying that the results match both criteria.

**Acceptance Scenarios**:

1. **Given** a user has both pending and completed tasks, **When** they select "Pending" filter and "Title A-Z" sort, **Then** only pending tasks are displayed in alphabetical order by title
2. **Given** a user has both pending and completed tasks, **When** they select "Completed" filter and "Newest first" sort, **Then** only completed tasks are displayed in descending order by creation date
3. **Given** a user has applied both filter and sort, **When** they change either the filter or sort option, **Then** the list updates to reflect the new combined criteria

---

### Edge Cases

- What happens when a user enters an invalid query parameter value (e.g., status=invalid_value)?
- How does the system handle a request with both filter and sort parameters that result in an empty list?
- What occurs when the due_date field is not present but sort=due_date is requested?
- How does the system behave when a user's JWT token expires during a filter/sort operation?
- What happens when the database is temporarily unavailable during a filtered/sorted query?

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST support status query parameter on GET /api/{user_id}/tasks with values: all, pending, completed (default: all)
- **FR-002**: System MUST support sort query parameter on GET /api/{user_id}/tasks with values: created, title, due_date (default: created)
- **FR-003**: System MUST filter tasks by completion status when status parameter is provided (pending: completed=false, completed: completed=true, all: no filter)
- **FR-004**: System MUST sort tasks by the specified field when sort parameter is provided (created: by created_at, title: by title, due_date: by due_date if column exists)
- **FR-005**: System MUST apply both filter and sort parameters when both are provided in the same request
- **FR-006**: System MUST return 422 error with clear message when invalid query parameter values are provided
- **FR-007**: System MUST maintain user data isolation by ensuring all operations are restricted to authenticated user's tasks only
- **FR-008**: System MUST provide frontend UI controls (dropdowns/selects) for status filter and sort options
- **FR-009**: System MUST update task list dynamically without full page reload when filter/sort options change
- **FR-010**: System MUST show loading state during fetch operations triggered by filter/sort changes
- **FR-011**: System MUST preserve existing functionality when no query parameters are provided (backward compatibility)
- **FR-012**: System MUST use efficient database queries with existing indexes for filtering and sorting operations
- **FR-013**: System MUST validate JWT tokens for all requests (401 for invalid/missing tokens)
- **FR-014**: System MUST document query parameters in the API specification
- **FR-015**: System MUST handle the case where due_date field doesn't exist but sort=due_date is requested (return 422 Unprocessable Entity with response: {"detail": "Sorting by due_date is not supported (column missing)"})

### Key Entities

- **Task**: Represents a user's task with properties: id (int), title (string, 1-200 chars), description (string, optional, max 1000 chars), completed (boolean, default false), user_id (string, foreign key to user), created_at (timestamp), updated_at (timestamp)

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Users can successfully filter tasks by status (all, pending, completed) via the UI and API
- **SC-002**: Users can successfully sort tasks by creation date and title via the UI and API
- **SC-003**: Users can combine filtering and sorting operations to get precisely the subset of tasks they want
- **SC-004**: Filtered and sorted API requests return results in under 500ms for datasets up to 1000 tasks
- **SC-005**: Frontend UI updates task list without full page reload when filter/sort options change
- **SC-006**: Invalid query parameters return 422 error with clear, actionable error messages
- **SC-007**: 100% of requests for other users' tasks continue to return 403 or 404 responses (maintain security)
- **SC-008**: No regression in basic task list functionality when no query parameters are used
- **SC-009**: Frontend UI shows appropriate loading states during filter/sort operations
- **SC-010**: All filter and sort combinations work correctly together without conflicts
- **SC-011**: Database queries use existing indexes efficiently for filtering and sorting operations
- **SC-012**: API documentation is updated to reflect new query parameters and their valid values