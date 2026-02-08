# Data Model: Enhanced Task Model

## Overview

This document describes the enhanced Task model that includes auto-generated unique IDs, creation timestamps, and default completion status as specified in the feature requirements.

## Entity: Task

### Properties

| Property | Type | Required | Default | Description |
|----------|------|----------|---------|-------------|
| id | integer | Yes | Auto-generated | Unique incremental identifier starting from 1 |
| title | string | Yes | N/A | The task title or name |
| description | string | No | Empty string | Detailed description of the task |
| completed | boolean | Yes | False | Status indicating if the task is completed |
| created_at | datetime | Yes | Current datetime | Timestamp when the task was created |

### Relationships

- No relationships with other entities (standalone entity)

### Validation Rules

1. **ID Uniqueness**: Each task must have a unique ID within the application session
2. **ID Incremental**: New tasks receive the next available incremental ID
3. **Title Required**: Title field cannot be empty or null
4. **Completed Default**: New tasks default to completed=False
5. **Created_at Default**: New tasks automatically set created_at to current datetime

### State Transitions

- **Creation**: When a task is created, id is auto-generated, completed=False, and created_at is set to current datetime
- **Completion**: A task can transition from completed=False to completed=True via the mark complete feature
- **Reversion**: A task can transition from completed=True back to completed=False via the mark incomplete feature

## Implementation Details

### ID Generation Strategy

- Use a class-level counter to track the next available ID
- Increment the counter each time a new task is created
- Initialize to 1 for the first task in the session

### Timestamp Handling

- Use `datetime.now()` to capture the current time when creating tasks
- Store as datetime object for proper comparison and manipulation
- Format as ISO 8601 string for display and serialization

## Example

```python
# Example of a task instance
{
    "id": 1,
    "title": "Implement ID generation",
    "description": "Add auto-incremental ID functionality",
    "completed": False,
    "created_at": "2025-01-04T10:30:00.123456"
}
```

## Constraints

- IDs are unique only within a single application session (reset on restart)
- Creation timestamp is set once and never modified
- Task properties can be updated except for the ID and created_at fields