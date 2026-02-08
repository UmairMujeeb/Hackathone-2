// Frontend test for combined filter and sort user experience
// specs/003-task-filter-sort/test-frontend-experience.md

## Frontend User Experience Test: Combined Filter and Sort

This document outlines the testing approach for the combined filter and sort user experience on the frontend.

### Test Scenario 1: Filter by Status and Sort by Title

**Objective**: Verify that users can filter tasks by status and sort by title simultaneously.

**Steps**:
1. User logs in to the application
2. User navigates to the tasks page
3. User creates multiple tasks with different titles and completion statuses
4. User selects "Pending" from the status filter dropdown
5. User selects "Title A-Z" from the sort order dropdown
6. Verify that the task list updates to show only pending tasks sorted alphabetically by title
7. Verify that the URL reflects the selected parameters (e.g., ?status=pending&sort=title)
8. Verify that loading state is displayed during the fetch operation

**Expected Result**: Only pending tasks appear in the list, sorted alphabetically by title (A-Z).

### Test Scenario 2: Filter by Status and Sort by Creation Date

**Objective**: Verify that users can filter tasks by status and sort by creation date simultaneously.

**Steps**:
1. User has multiple tasks with different creation dates and completion statuses
2. User selects "Completed" from the status filter dropdown
3. User selects "Newest first" from the sort order dropdown
4. Verify that the task list updates to show only completed tasks sorted by creation date (newest first)
5. Verify that the URL reflects the selected parameters (e.g., ?status=completed&sort=created)
6. Verify that loading state is displayed during the fetch operation

**Expected Result**: Only completed tasks appear in the list, sorted by creation date (newest first).

### Test Scenario 3: Changing Filter While Sort Remains

**Objective**: Verify that changing the filter preserves the current sort order.

**Steps**:
1. User has tasks with different statuses and titles
2. User sets sort to "Title A-Z"
3. User sets filter to "Pending" - list shows pending tasks sorted A-Z
4. User changes filter to "Completed" - list should show completed tasks sorted A-Z
5. User changes filter to "All" - list should show all tasks sorted A-Z

**Expected Result**: When changing filters, the sort order remains consistent.

### Test Scenario 4: Changing Sort While Filter Remains

**Objective**: Verify that changing the sort order preserves the current filter.

**Steps**:
1. User has tasks with different statuses and titles
2. User sets filter to "Pending" - list shows pending tasks
3. User sets sort to "Title A-Z" - list shows pending tasks sorted A-Z
4. User changes sort to "Newest first" - list should show pending tasks sorted by creation date
5. User changes sort to "Title Z-A" - list should show pending tasks sorted Z-A

**Expected Result**: When changing sort options, the filter remains consistent.

### Test Scenario 5: URL Parameter Persistence

**Objective**: Verify that filter and sort parameters are maintained in the URL and persist across page reloads.

**Steps**:
1. User applies a filter (e.g., "Pending") and sort (e.g., "Title A-Z")
2. User reloads the page
3. Verify that the same filter and sort options are applied automatically
4. Verify that the task list shows the correct filtered and sorted results

**Expected Result**: Filter and sort selections are preserved across page reloads via URL parameters.

### Test Scenario 6: Default Behavior Verification

**Objective**: Verify that when no filter or sort parameters are present, the default behavior (all tasks, newest first) is applied.

**Steps**:
1. User visits the tasks page without any query parameters
2. Verify that all tasks are displayed
3. Verify that tasks are sorted by creation date (newest first)
4. Verify that both filter and sort dropdowns show their default values

**Expected Result**: Default behavior shows all tasks sorted by creation date (newest first).

### Test Scenario 7: Responsive UI Behavior

**Objective**: Verify that the filter and sort controls work properly on different screen sizes.

**Steps**:
1. Test the filter and sort dropdowns on desktop resolution
2. Test the filter and sort dropdowns on tablet resolution
3. Test the filter and sort dropdowns on mobile resolution
4. Verify that the controls remain accessible and functional on all screen sizes
5. Verify that the task list updates correctly regardless of screen size

**Expected Result**: Filter and sort functionality works consistently across all device sizes.

### Test Scenario 8: Loading State During Operations

**Objective**: Verify that appropriate loading states are shown during filter/sort operations.

**Steps**:
1. User applies a filter or sort change
2. Verify that a loading indicator appears during the API fetch
3. Verify that the loading indicator disappears once the new task list is loaded
4. Verify that the UI remains responsive during the loading state

**Expected Result**: Loading state is displayed during API operations to provide user feedback.