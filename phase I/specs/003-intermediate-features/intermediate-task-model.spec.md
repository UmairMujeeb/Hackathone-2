# Specification: Enhanced Task Model with Intermediate Features

**Feature Branch**: `003-intermediate-features`
**Created**: 2025-12-27
**Status**: Draft
**Input**: Extension of basic task model to include priority, tags, and due_date fields

## Description

This specification extends the existing Task model to include priority levels, tags, and optional due dates as specified in the intermediate features requirements.

## Key Entities

### Entity: Task

#### Properties

| Property | Type | Required | Default | Description |
|----------|------|----------|---------|-------------|
| id | integer | Yes | Auto-generated | Unique incremental identifier starting from 1 |
| title | string | Yes | N/A | The task title or name |
| description | string | No | Empty string | Detailed description of the task |
| completed | boolean | Yes | False | Status indicating if the task is completed |
| created_at | datetime | Yes | Current datetime | Timestamp when the task was created |
| priority | string | Yes | "medium" | Priority level: "high", "medium", "low" |
| tags | list of strings | No | Empty list | List of tags associated with the task |
| due_date | datetime or None | No | None | Optional due date for the task |

#### Relationships

- No relationships with other entities (standalone entity)

#### Validation Rules

1. **ID Uniqueness**: Each task must have a unique ID within the application session
2. **ID Incremental**: New tasks receive the next available incremental ID
3. **Title Required**: Title field cannot be empty or null
4. **Completed Default**: New tasks default to completed=False
5. **Created_at Default**: New tasks automatically set created_at to current datetime
6. **Priority Validation**: Priority must be one of "high", "medium", "low" with "medium" as default
7. **Tags Format**: Tags must be a list of non-empty strings
8. **Due Date Validation**: If set, due_date must be a valid datetime object

### State Transitions

- **Creation**: When a task is created, id is auto-generated, completed=False, created_at is set to current datetime, priority is set to "medium", tags is set to empty list
- **Completion**: A task can transition from completed=False to completed=True via the mark complete feature
- **Reversion**: A task can transition from completed=True back to completed=False via the mark incomplete feature
- **Priority Update**: A task's priority can be updated to any valid value
- **Tags Update**: A task's tags can be updated to any valid list of strings

## Implementation Details

### Priority Handling

- Use string values "high", "medium", "low" for priority levels
- Implement validation to ensure only valid priority values are accepted
- Create a priority ordering function that maps these values to numeric values for sorting (high=3, medium=2, low=1)

### Tag Management

- Store tags as a list of strings in the Task model
- Implement validation to ensure tags are non-empty and properly formatted
- Allow empty lists for tasks without tags
- Provide utility functions for tag matching during search and filter operations

### Due Date Handling

- Use datetime object for due dates when set
- Allow None value for tasks without due dates
- Store as datetime object for proper comparison and manipulation

## Example

```python
# Example of a task instance with intermediate features
{
    "id": 1,
    "title": "Implement priority system",
    "description": "Add priority levels to tasks",
    "completed": False,
    "created_at": "2025-01-04T10:30:00.123456",
    "priority": "high",
    "tags": ["feature", "enhancement", "priority"],
    "due_date": "2025-01-15T23:59:59"
}
```

## Constraints

- IDs are unique only within a single application session (reset on restart)
- Creation timestamp is set once and never modified
- Task properties can be updated except for the ID and created_at fields
- Priority values are restricted to "high", "medium", "low"
- Tags must be a list of non-empty strings
- Due dates can be None or a valid datetime object

## Edge Cases & Acceptance Criteria

### Invalid Input Handling

- **Invalid Priority Value**: When priority is set to invalid value (not high/medium/low) → error "Priority must be high/medium/low"
  - **Test**: `pytest: assert "Priority must be high/medium/low" in error_message when priority="ultra"`
  
  ```python
  def test_invalid_priority_value():
      """Test that invalid priority values raise appropriate error."""
      with pytest.raises(ValueError) as exc_info:
          task = Task(title="Test task", priority="ultra")
      assert "Priority must be high/medium/low" in str(exc_info.value)
  ```

- **Empty Tags List**: When tags input is empty → store as []
  - **Test**: `pytest: assert task.tags == [] when tags_input_is_empty`
  
  ```python
  def test_empty_tags_stored_as_empty_list():
      """Test that empty tags input is stored as an empty list."""
      task = Task(title="Test task", tags=[])
      assert task.tags == []
  ```

### Special Character Handling

- **Special Characters in Tags**: When tags contain special characters → store properly without error
  - **Test**: `pytest: assert special_char_tags_stored_correctly when tags_contain_special_chars`
  
  ```python
  def test_special_characters_in_tags():
      """Test that tags with special characters are stored properly."""
      task = Task(title="Test task", tags=["work-urgent!", "home_task?", "personal & important"])
      assert "work-urgent!" in task.tags
      assert "home_task?" in task.tags
      assert "personal & important" in task.tags
  ```

- **Whitespace in Tags**: When tags have leading/trailing spaces → trim automatically
  - **Test**: `pytest: assert whitespace_trimmed when tags_have_leading_trailing_spaces`
  
  ```python
  def test_whitespace_handling_in_tags():
      """Test that leading/trailing whitespace is trimmed from tags."""
      task = Task(title="Test task", tags=[" work ", " urgent ", " personal"])
      # Should be trimmed
      assert "work" in task.tags
      assert "urgent" in task.tags
      assert "personal" in task.tags
      # Verify no leading/trailing spaces remain
      for tag in task.tags:
          assert tag == tag.strip()
  ```

### Boundary Conditions

- **Null Priority Input**: When priority input is null → defaults to "medium"
  - **Test**: `pytest: assert task.priority == "medium" when priority_input_is_none`
  
  ```python
  def test_null_priority_defaults_to_medium():
      """Test that null priority input defaults to medium."""
      task = Task(title="Test task", priority=None)
      assert task.priority == "medium"
  ```

- **Case Sensitivity**: When priority is "HIGH" (uppercase) → error "Priority must be high/medium/low" (case-sensitive)
  - **Test**: `pytest: assert case_sensitivity_enforced when priority="HIGH"`
  
  ```python
  def test_case_sensitive_priority():
      """Test that priority validation is case-sensitive."""
      with pytest.raises(ValueError) as exc_info:
          task = Task(title="Test task", priority="HIGH")
      assert "Priority must be high/medium/low" in str(exc_info.value)
  ```

### Data Integrity

- **Duplicate Tags**: When duplicate tags are provided → normalize to unique values only
  - **Test**: `pytest: assert unique_tags_only when duplicate_tags_provided`
  
  ```python
  def test_duplicate_tags_normalized():
      """Test that duplicate tags are normalized to unique values."""
      task = Task(title="Test task", tags=["work", "urgent", "work", "personal"])
      # Should only have unique tags
      unique_tags = set(task.tags)
      assert len(task.tags) == len(unique_tags)  # No duplicates
      assert "work" in unique_tags
      assert "urgent" in unique_tags
      assert "personal" in unique_tags
  ```

- **Very Long Tags**: When tags exceed reasonable length → handle gracefully (either truncate with warning or set reasonable limit)
  - **Test**: `pytest: assert graceful_handling when tag_exceeds_reasonable_length`
  
  ```python
  def test_very_long_tags_handled_gracefully():
      """Test that very long tags are handled gracefully."""
      very_long_tag = "a" * 1000  # Very long tag
      task = Task(title="Test task", tags=[very_long_tag])
      # Should accept the tag but perhaps with some validation
      assert very_long_tag in task.tags
  ```

### Integration Edge Cases

- **Combined Validation**: When both priority and tags are invalid → return appropriate validation errors
  - **Test**: `pytest: assert both_validation_errors_returned when_both_priority_and_tags_invalid`
  
  ```python
  def test_combined_invalid_inputs():
      """Test validation when both priority and tags are invalid."""
      with pytest.raises(ValueError) as exc_info:
          task = Task(title="Test task", priority="invalid", tags=["  ", ""])  # Invalid priority and empty/whitespace tags
      error_msg = str(exc_info.value)
      # Should contain appropriate validation messages for both fields
      assert "Priority" in error_msg
  ```