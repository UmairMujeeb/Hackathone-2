# Data Model: Enhanced Task Model with Intermediate Features

## Overview

This document describes the enhanced Task model that includes priority levels, tags, and optional due dates as specified in the intermediate features requirements.

## Entity: Task

### Properties

| Property | Type | Required | Default | Description |
|----------|------|----------|---------|-------------|
| id | integer | Yes | Auto-generated | Unique incremental identifier starting from 1 |
| title | string | Yes | N/A | The task title or name |
| description | string | No | Empty string | Detailed description of the task |
| completed | boolean | Yes | False | Status indicating if the task is completed |
| created_at | datetime | Yes | Current datetime | Timestamp when the task was created |
| priority | string | Yes | "medium" | Priority level: "high", "medium", or "low" |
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