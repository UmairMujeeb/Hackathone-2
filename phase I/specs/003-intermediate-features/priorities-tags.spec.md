# Specification: Priorities & Tags/Categories Feature

**Feature Branch**: `003-intermediate-features`
**Created**: 2025-12-27
**Status**: Draft
**Input**: Implementation of priority levels and tags for task organization

## Description

This feature allows users to assign priority levels and tags to tasks for better organization and filtering. Priority levels are "high", "medium", and "low" with "medium" as the default. Tags are a list of strings that can be associated with each task.

## Inputs/Outputs

**Inputs:**
- Priority level: string ("high", "medium", "low")
- Tags: list of strings (comma-separated in console input)

**Outputs:**
- Task with assigned priority and tags
- Validation errors for invalid inputs

## Functional Requirements

- **FR-001**: System MUST allow users to specify priority when creating a task (default: "medium")
- **FR-002**: System MUST allow users to specify tags when creating a task (default: empty list)
- **FR-003**: System MUST allow users to update priority when editing a task
- **FR-004**: System MUST allow users to update tags when editing a task
- **FR-005**: System MUST validate priority values to ensure they are "high", "medium", or "low"
- **FR-006**: System MUST allow multiple tags per task
- **FR-007**: System MUST allow empty tags list
- **FR-008**: System MUST display priority and tags when viewing tasks
- **FR-009**: System MUST provide a way to input priority and tags in the console interface

## Acceptance Criteria

1. **Given** I'm adding a new task, **When** I specify priority and tags, **Then** the task is created with these values
2. **Given** I have a task with priority and tags, **When** I view the task, **Then** I can see its priority and tags
3. **Given** I have a task with priority and tags, **When** I update its priority and tags, **Then** the changes are saved
4. **Given** I enter an invalid priority value, **When** I try to save the task, **Then** an error is shown and the task is not saved
5. **Given** I enter valid tags, **When** I save the task, **Then** all tags are stored correctly

## Edge Cases & Acceptance Criteria

### Priority Edge Cases

- **Invalid Priority Input**: When priority input is "ultra" → error "Priority must be high/medium/low"
  - **Test**: `pytest: assert "Priority must be high/medium/low" in error_message when priority="ultra"`
  
  ```python
  def test_invalid_priority_input():
      """Test that invalid priority values raise appropriate error."""
      with pytest.raises(ValueError) as exc_info:
          task = Task(title="Test task", priority="ultra")
      assert "Priority must be high/medium/low" in str(exc_info.value)
  ```

- **Null Priority Input**: When priority input is null → defaults to "medium"
  - **Test**: `pytest: assert task.priority == "medium" when priority=None`
  
  ```python
  def test_null_priority_defaults_to_medium():
      """Test that null priority defaults to medium."""
      task = Task(title="Test task", priority=None)
      assert task.priority == "medium"
  ```

- **Case Sensitivity**: When priority input is "HIGH" → error "Priority must be high/medium/low" (case-sensitive)
  - **Test**: `pytest: assert "Priority must be high/medium/low" in error_message when priority="HIGH"`
  
  ```python
  def test_case_sensitive_priority():
      """Test that priority validation is case-sensitive."""
      with pytest.raises(ValueError) as exc_info:
          task = Task(title="Test task", priority="HIGH")
      assert "Priority must be high/medium/low" in str(exc_info.value)
  ```

### Tags Edge Cases

- **Empty Tags Input**: When tags input is empty → store as []
  - **Test**: `pytest: assert task.tags == [] when tags=[]`
  
  ```python
  def test_empty_tags_stored_as_empty_list():
      """Test that empty tags are stored as an empty list."""
      task = Task(title="Test task", tags=[])
      assert task.tags == []
  ```

- **Duplicate Tags**: When tags contain duplicates → normalize to unique values only
  - **Test**: `pytest: assert len(task.tags) == len(set(task.tags)) when duplicate_tags_added`
  
  ```python
  def test_duplicate_tags_normalized():
      """Test that duplicate tags are normalized to unique values."""
      task = Task(title="Test task", tags=["work", "urgent", "work", "personal"])
      # Should only have unique tags
      assert len(task.tags) == len(set(task.tags))
      assert "work" in task.tags
      assert "urgent" in task.tags
      assert "personal" in task.tags
  ```

- **Special Characters in Tags**: When tags contain special characters → store properly
  - **Test**: `pytest: assert special_char_tag in task.tags when tags=["work-urgent!", "home_task?"]`
  
  ```python
  def test_special_characters_in_tags():
      """Test that tags with special characters are stored properly."""
      task = Task(title="Test task", tags=["work-urgent!", "home_task?", "personal & important"])
      assert "work-urgent!" in task.tags
      assert "home_task?" in task.tags
      assert "personal & important" in task.tags
  ```

- **Whitespace Handling**: When tags have leading/trailing spaces → trim automatically
  - **Test**: `pytest: assert "work" in task.tags when tags=[" work ", " urgent "]`
  
  ```python
  def test_whitespace_handling_in_tags():
      """Test that leading/trailing whitespace is trimmed from tags."""
      task = Task(title="Test task", tags=[" work ", " urgent ", " personal"])
      assert "work" in task.tags
      assert "urgent" in task.tags
      assert "personal" in task.tags
      # Verify no leading/trailing spaces
      for tag in task.tags:
          assert tag == tag.strip()
  ```

### Combined Edge Cases

- **Both Invalid Priority and Tags**: When both priority and tags are invalid → return both validation errors
  - **Test**: `pytest: assert both_priority_and_tag_errors_present when both_invalid`
  
  ```python
  def test_both_invalid_priority_and_tags():
      """Test validation when both priority and tags are invalid."""
      with pytest.raises(ValueError) as exc_info:
          task = Task(title="Test task", priority="invalid", tags=["  ", ""])
      error_msg = str(exc_info.value)
      assert "Priority must be high/medium/low" in error_msg
      # Should have appropriate error for empty/whitespace-only tags
  ```

## Integration

This feature integrates with:
- The enhanced Task model to store priority and tags
- The TaskService to handle operations with priority and tags
- The CLI interface to allow user input
- The search functionality to enable filtering by priority and tags
- The sorting functionality to enable sorting by priority