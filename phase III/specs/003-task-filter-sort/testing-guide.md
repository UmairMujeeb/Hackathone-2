# Testing Guide: Task Filtering and Sorting Feature

## Overview
This guide provides instructions for testing the Task Filtering and Sorting feature that extends the existing task list endpoint with query parameters for filtering by completion status and sorting by key fields.

## Prerequisites
- Backend server running on http://localhost:8000
- Frontend server running on http://localhost:3000
- Valid JWT authentication token (from login via Better Auth)
- At least 5-6 tasks created with mixed completion status (some pending, some completed)

## Test Scenarios

### 1. Backend API Testing

#### Test Status Filtering
1. **GET /api/{user_id}/tasks?status=all**
   - Expected: Returns all tasks for the authenticated user (same as no parameter)
   - Verify: All tasks appear in the response

2. **GET /api/{user_id}/tasks?status=pending**
   - Expected: Returns only incomplete tasks for the authenticated user
   - Verify: Only tasks with completed=false appear in the response

3. **GET /api/{user_id}/tasks?status=completed**
   - Expected: Returns only completed tasks for the authenticated user
   - Verify: Only tasks with completed=true appear in the response

#### Test Sort Functionality
1. **GET /api/{user_id}/tasks?sort=created**
   - Expected: Returns all tasks sorted by creation date (newest first)
   - Verify: Tasks are ordered with most recently created first

2. **GET /api/{user_id}/tasks?sort=title**
   - Expected: Returns all tasks sorted alphabetically by title (A-Z)
   - Verify: Tasks are ordered alphabetically by title

#### Test Combined Filter and Sort
1. **GET /api/{user_id}/tasks?status=pending&sort=title**
   - Expected: Returns only pending tasks sorted alphabetically by title
   - Verify: Only incomplete tasks appear, ordered alphabetically

2. **GET /api/{user_id}/tasks?status=completed&sort=created**
   - Expected: Returns only completed tasks sorted by creation date (newest first)
   - Verify: Only completed tasks appear, ordered by creation date

#### Test Error Handling
1. **GET /api/{user_id}/tasks?status=invalid_value**
   - Expected: Returns 422 Unprocessable Entity with error message
   - Verify: Response contains error detail about valid status values

2. **GET /api/{user_id}/tasks?sort=invalid_value**
   - Expected: Returns 422 Unprocessable Entity with error message
   - Verify: Response contains error detail about valid sort values

3. **GET /api/{user_id}/tasks?sort=due_date** (when field doesn't exist)
   - Expected: Returns 400 Bad Request with "Sorting by due_date is not supported yet (column missing)"
   - Verify: Appropriate error message for unsupported sort field

#### Test User Isolation
1. **GET /api/{other_user_id}/tasks?status=pending** (with JWT for different user)
   - Expected: Returns 403 Forbidden or 404 Not Found
   - Verify: No access to other users' tasks

### 2. Frontend UI Testing

#### Test Filter Controls
1. Navigate to http://localhost:3000/tasks
2. Select "Pending" from the status filter dropdown
   - Expected: Task list updates to show only incomplete tasks
   - Verify: URL updates to include ?status=pending parameter

3. Select "Completed" from the status filter dropdown
   - Expected: Task list updates to show only completed tasks
   - Verify: URL updates to include ?status=completed parameter

4. Select "All" from the status filter dropdown
   - Expected: Task list updates to show all tasks
   - Verify: URL parameter changes accordingly

#### Test Sort Controls
1. Select "Newest first" from the sort dropdown
   - Expected: Task list updates to show tasks in descending order by creation date
   - Verify: URL updates to include sort parameter

2. Select "Title A-Z" from the sort dropdown
   - Expected: Task list updates to show tasks in ascending alphabetical order by title
   - Verify: URL updates to include sort=title parameter

3. Select "Title Z-A" from the sort dropdown
   - Expected: Task list updates to show tasks in descending alphabetical order by title
   - Verify: URL updates to include appropriate sort parameter

#### Test Combined Functionality
1. Set status filter to "Pending" and sort to "Title A-Z"
   - Expected: Only pending tasks appear, sorted alphabetically by title
   - Verify: Both parameters appear in URL (?status=pending&sort=title)

2. Change sort to "Newest first" while keeping status filter as "Pending"
   - Expected: Only pending tasks appear, sorted by creation date (newest first)
   - Verify: URL updates with new sort parameter while keeping status

#### Test Loading States
1. Change filter/sort options rapidly
   - Expected: Loading state appears during fetch operations
   - Verify: UI remains responsive during data updates

#### Test Default Behavior
1. Visit http://localhost:3000/tasks without any query parameters
   - Expected: Shows all tasks sorted by creation date (newest first)
   - Verify: Matches default API behavior

### 3. Performance Testing
1. With a large number of tasks (>100), apply different filter/sort combinations
   - Expected: Response times under 500ms
   - Verify: Efficient database queries using existing indexes

### 4. Edge Case Testing
1. Apply filter that results in empty list
   - Expected: Shows "No tasks match your current filter" message
   - Verify: UI handles empty results gracefully

2. Test with invalid query parameters in URL
   - Expected: Appropriate error handling without crashing
   - Verify: Error messages are user-friendly

## Success Criteria Verification

### Functional Requirements
- [ ] Users can filter tasks by status (all, pending, completed)
- [ ] Users can sort tasks by creation date and title
- [ ] Users can combine filtering and sorting operations
- [ ] Invalid query parameters return appropriate error responses
- [ ] All operations are restricted to authenticated user's tasks only

### User Experience
- [ ] Filter/sort changes update the task list without full page reload
- [ ] Loading states are displayed during fetch operations
- [ ] URL parameters update to reflect current filter/sort state
- [ ] Default behavior works when no parameters are provided

### Security
- [ ] Users cannot access other users' tasks
- [ ] Proper authentication required for all operations
- [ ] Error responses don't leak sensitive information

## Expected Results

After completing these tests, you should verify that:
1. All API endpoints work correctly with query parameters
2. Frontend UI properly implements filter and sort controls
3. User isolation is maintained across all operations
4. Performance meets requirements (sub-500ms response times)
5. Error handling is appropriate and user-friendly
6. The feature integrates seamlessly with existing functionality