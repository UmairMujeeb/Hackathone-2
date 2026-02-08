# Data Model: Enhanced Task Model with Edge Case Handling

## Overview

This document describes the enhanced Task model that properly handles edge cases for priority validation, empty tags, special character search, and stable sorting as specified in the edge case handling requirements.

## Entity: Task

### Properties

| Property | Type | Required | Default | Description |
|----------|------|----------|---------|-------------|
| id | integer | Yes | Auto-generated | Unique incremental identifier starting from 1 |
| title | string | Yes | N/A | The task title or name |
| description | string | No | Empty string | Detailed description of the task |
| completed | boolean | Yes | False | Status indicating if the task is completed |
| created_at | datetime | Yes | Current datetime | Timestamp when the task was created |
| priority | string | Yes | "medium" | Priority level: "high", "medium", "low" with validation |
| tags | list of strings | No | Empty list | List of tags associated with the task |
| due_date | datetime or None | No | None | Optional due date for the task |

### Relationships

- No relationships with other entities (standalone entity)

### Validation Rules

1. **ID Uniqueness**: Each task must have a unique ID within the application session
2. **ID Incremental**: New tasks receive the next available incremental ID
3. **Title Required**: Title field cannot be empty or null
4. **Completed Default**: New tasks default to completed=False
5. **Created_at Default**: New tasks automatically set created_at to current datetime
6. **Priority Validation**: Priority must be one of "high", "medium", "low" with "medium" as default; invalid values raise ValueError with clear message
7. **Tags Format**: Tags must be a list of non-empty strings; empty inputs are converted to empty lists
8. **Due Date Validation**: If set, due_date must be a valid datetime object

### State Transitions

- **Creation**: When a task is created, id is auto-generated, completed=False, created_at is set to current datetime, priority is validated and set to "medium" if default, tags are validated and set to empty list if empty input
- **Completion**: A task can transition from completed=False to completed=True via the mark complete feature
- **Reversion**: A task can transition from completed=True back to completed=False via the mark incomplete feature
- **Priority Update**: A task's priority can be updated to any valid value; invalid values raise appropriate error
- **Tags Update**: A task's tags can be updated to any valid list of strings; empty inputs are converted to empty lists

## Implementation Details

### Priority Handling with Validation

- Use string values "high", "medium", "low" for priority levels
- Implement validation function that raises ValueError with clear message for invalid inputs
- Create a priority ordering function that maps these values to numeric values for sorting (high=3, medium=2, low=1)

### Tag Management with Empty Handling

- Store tags as a list of strings in the Task model
- Implement validation to ensure tags are non-empty and properly formatted
- Convert empty inputs to empty lists explicitly
- Allow empty lists for tasks without tags
- Provide utility functions for tag validation and normalization

### Search Query Sanitization

- Use Python's `re.escape()` function to properly escape special characters in search queries
- Apply escaping to title, description, and tags search operations
- Maintain case-insensitive matching after escaping special characters
- Handle empty search queries gracefully by returning all tasks

### Stable Sort Implementation

- Use Python's built-in `sorted()` function with tuple keys for stable sorting
- For priority sorting: map string values to numeric values for proper ordering, use creation date as secondary criterion
- Implement both ascending and descending sort options
- Handle equal values by maintaining consistent ordering based on creation date

## Example

```python
# Example of a task instance with edge case handling
{
    "id": 1,
    "title": "Implement priority validation",
    "description": "Add validation for priority inputs",
    "completed": False,
    "created_at": "2025-01-05T10:30:00.123456",
    "priority": "high",  # Validated to ensure it's one of "high", "medium", "low"
    "tags": ["feature", "validation", "priority"],  # Empty inputs become []
    "due_date": "2025-01-15T23:59:59"
}
```

## Constraints

- IDs are unique only within a single application session (reset on restart)
- Creation timestamp is set once and never modified
- Task properties can be updated except for the ID and created_at fields
- Priority values are restricted to "high", "medium", "low" with validation
- Tags must be a list of non-empty strings; empty inputs become []
- Due dates can be None or a valid datetime object
- Special characters in search queries are properly escaped to prevent errors
- Equal priority tasks maintain consistent ordering based on creation date