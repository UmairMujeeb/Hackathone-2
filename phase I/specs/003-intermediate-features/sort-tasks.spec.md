# Specification: Sort Tasks Feature

**Feature Branch**: `003-intermediate-features`
**Created**: 2025-12-27
**Status**: Draft
**Input**: Implementation of task sorting capabilities by various criteria

## Description

This feature allows users to sort their tasks by different criteria including priority, title alphabetically, and creation date. The system provides multiple sorting options with a default sort order.

## Inputs/Outputs

**Inputs:**
- Sort method: priority, title, creation date, or due date
- Sort direction: ascending or descending (default: descending for dates, specific for priority)

**Outputs:**
- List of tasks sorted according to the selected criteria
- Appropriate handling of tasks with identical sorting values

## Functional Requirements

- **FR-001**: System MUST implement sorting by priority (high > medium > low)
- **FR-002**: System MUST implement alphabetical sorting by title
- **FR-003**: System MUST implement sorting by creation date (default descending)
- **FR-004**: System MUST implement sorting by due date (if implemented) with null values at the end
- **FR-005**: System MUST allow user to select sort method in the View menu
- **FR-006**: System MUST maintain default sort order (by creation date descending)
- **FR-007**: System MUST handle tasks with identical sorting values appropriately (secondary sort or consistent ordering)
- **FR-008**: System MUST provide clear indication of current sort method to the user

## Acceptance Criteria

1. **Given** I have tasks with different priorities, **When** I sort by priority, **Then** tasks are displayed with high priority first, then medium, then low
2. **Given** I have tasks with different titles, **When** I sort alphabetically, **Then** tasks are displayed in alphabetical order by title
3. **Given** I have tasks created at different times, **When** I sort by creation date, **Then** tasks are displayed with most recent first
4. **Given** I have tasks with identical priorities, **When** I sort by priority, **Then** tasks with the same priority maintain a consistent order
5. **Given** I select a sort method, **When** I view tasks, **Then** tasks are displayed in the correct order according to the selected method
6. **Given** I have tasks with due dates, **When** I sort by due date, **Then** tasks are ordered by due date with null values at the end

## Edge Cases & Acceptance Criteria

### Stable Sort Requirements

- **Same Priority Values**: When multiple tasks have same priority → use creation date as secondary sort (stable sort)
  - **Test**: `pytest: assert creation_order_preserved when same_priority_tasks_sorted`
  
  ```python
  def test_same_priority_stable_sort():
      """Test that tasks with the same priority maintain consistent order based on creation date."""
      service = TaskService()
      
      # Add tasks with same priority but at different times
      task1 = service.add_task("First same-priority task", priority="high")
      task2 = service.add_task("Second same-priority task", priority="high")
      task3 = service.add_task("Third same-priority task", priority="high")
      
      # Sort by priority
      sorted_tasks = service.sort_tasks("priority", "desc")
      
      # Tasks with same priority should maintain creation order
      high_priority_tasks = [t for t in sorted_tasks if t.priority == "high"]
      # Should maintain chronological order for same priority
      assert high_priority_tasks[0].id < high_priority_tasks[1].id < high_priority_tasks[2].id
  ```

- **Mixed Null Values**: When sorting by due date with some null values → nulls appear at end regardless of asc/desc
  - **Test**: `pytest: assert null_due_dates_last when sort_by_due_date_with_mixed_nulls`
  
  ```python
  def test_mixed_null_values_in_sort():
      """Test that null due dates appear at the end when sorting by due date."""
      from datetime import datetime
      service = TaskService()
      
      # Add tasks with various due date states
      task_with_early_due = service.add_task("Early due task", due_date=datetime(2024, 1, 1))
      task_with_late_due = service.add_task("Late due task", due_date=datetime(2025, 12, 31))
      task_no_due_date = service.add_task("No due date task", due_date=None)
      task_with_mid_due = service.add_task("Mid due task", due_date=datetime(2025, 6, 15))
      
      # Sort by due date ascending
      sorted_tasks = service.sort_tasks("due_date", "asc")
      
      # Find the position of the task with no due date
      no_due_date_positions = [i for i, t in enumerate(sorted_tasks) if t.due_date is None]
      assert len(no_due_date_positions) == 1
      # Task with no due date should be at the end
      assert no_due_date_positions[0] == len(sorted_tasks) - 1
  ```

### Sort Direction Edge Cases

- **Ascending vs Descending**: When toggling sort direction → order reverses appropriately for all sort types
  - **Test**: `pytest: assert order_reverses when sort_direction_changes_from_asc_to_desc`
  
  ```python
  def test_sort_direction_toggle():
      """Test that sort order reverses appropriately when direction changes."""
      service = TaskService()
      
      # Add tasks with different titles for alphabetical sorting
      task_a = service.add_task("Alpha task")
      task_b = service.add_task("Bravo task")
      task_c = service.add_task("Charlie task")
      
      # Sort ascending by title
      asc_sorted = service.sort_tasks("title", "asc")
      assert asc_sorted[0].title == "Alpha task"
      assert asc_sorted[-1].title == "Charlie task"
      
      # Sort descending by title
      desc_sorted = service.sort_tasks("title", "desc")
      assert desc_sorted[0].title == "Charlie task"
      assert desc_sorted[-1].title == "Alpha task"
  ```

- **Case Sensitivity in Title Sort**: When sorting by title → handle case appropriately (define behavior: case-sensitive vs insensitive)
  - **Test**: `pytest: assert consistent_case_handling when sort_by_title_with_mixed_case`
  
  ```python
  def test_case_sensitivity_in_title_sort():
      """Test how case is handled when sorting by title."""
      service = TaskService()
      
      # Add tasks with mixed case titles
      task_lower = service.add_task("alpha task")
      task_upper = service.add_task("CHARLIE task")
      task_mixed = service.add_task("bravo task")
      task_capital = service.add_task("Beta task")
      
      # Sort by title (assuming case-insensitive for better UX)
      sorted_tasks = service.sort_tasks("title", "asc")
      
      # Should be in order: alpha, Beta, bravo, CHARLIE (case insensitive)
      titles = [t.title.lower() for t in sorted_tasks]
      assert titles == ["alpha task", "beta task", "bravo task", "charlie task"]
  ```

### Boundary Conditions

- **Empty Task List**: When sorting an empty task list → return empty list without error
  - **Test**: `pytest: assert empty_list_returned when sort_empty_task_list`
  
  ```python
  def test_empty_task_list_sort():
      """Test that sorting an empty task list returns an empty list."""
      service = TaskService()
      
      # Sort an empty list
      sorted_tasks = service.sort_tasks("priority", "desc")
      
      assert sorted_tasks == []
  ```

- **Single Task**: When sorting a list with one task → return list with same task
  - **Test**: `pytest: assert single_task_unaffected when sort_single_task_list`
  
  ```python
  def test_single_task_sort():
      """Test that sorting a single task list returns the same task."""
      service = TaskService()
      original_task = service.add_task("Single task", priority="high")
      
      sorted_tasks = service.sort_tasks("priority", "desc")
      
      assert len(sorted_tasks) == 1
      assert sorted_tasks[0].id == original_task.id
  ```

### Invalid Input Handling

- **Invalid Sort Method**: When sort method is invalid (not priority/title/date) → use default sort or return error
  - **Test**: `pytest: assert default_sort_used_or_error when invalid_sort_method_provided`
  
  ```python
  def test_invalid_sort_method():
      """Test behavior when an invalid sort method is provided."""
      service = TaskService()
      service.add_task("Test task 1", priority="low")
      service.add_task("Test task 2", priority="high")
      
      # Try to sort by an invalid method
      with pytest.raises(ValueError) as exc_info:
          service.sort_tasks("invalid_method", "desc")
      assert "invalid sort method" in str(exc_info.value).lower()
  ```

- **Invalid Sort Direction**: When sort direction is invalid (not asc/desc) → use default direction or return error
  - **Test**: `pytest: assert default_direction_used_or_error when invalid_sort_direction_provided`
  
  ```python
  def test_invalid_sort_direction():
      """Test behavior when an invalid sort direction is provided."""
      service = TaskService()
      service.add_task("Test task 1", priority="low")
      service.add_task("Test task 2", priority="high")
      
      # Try to sort with an invalid direction
      with pytest.raises(ValueError) as exc_info:
          service.sort_tasks("priority", "sideways")
      assert "invalid sort direction" in str(exc_info.value).lower()
  ```

## Integration

This feature integrates with:
- The enhanced Task model to access priority, title, and date fields
- The TaskService to perform sorting operations
- The CLI interface to allow user selection of sort method
- The existing task display functionality to show sorted results