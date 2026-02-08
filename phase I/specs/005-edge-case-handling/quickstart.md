# Quickstart: Edge Case Handling for Task Search & Filter

## Overview

This quickstart guide demonstrates how to use the enhanced edge case handling features in the Todo app: validation for invalid priority inputs, proper handling of empty tags, special character escaping in search, and stable sorting for equal priority values.

## Prerequisites

- Python 3.13+
- UV package manager
- Git

## Setup

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd <repository-name>
   ```

2. Install dependencies using UV:
   ```bash
   uv sync
   ```

3. Navigate to the project directory:
   ```bash
   cd src/todo_app
   ```

## Using Edge Case Handling Features

### Invalid Priority Handling

When you enter an invalid priority value, the system will display a clear error message:

1. From the main menu, select "Add Task"
2. Enter the task title
3. When prompted for priority, enter an invalid value like "ultra"
4. The system will display: "Error: Priority must be high/medium/low"
5. You'll be prompted to enter a valid priority value

```python
# Example of validation in code
from models.task import Task

# This will raise a ValueError with the message "Priority must be high/medium/low"
try:
    task = Task(title="Test task", priority="ultra")
except ValueError as e:
    print(f"Validation error: {e}")
    # Handle the error appropriately
```

### Empty Tags Handling

When creating or updating tasks with no tags, the system properly handles empty inputs:

```python
# Creating a task with no tags - will be stored as an empty list
task = Task(title="Task with no tags", tags=[])
print(f"Task tags: {task.tags}")  # Output: Task tags: []

# The system ensures empty inputs are converted to empty lists
task_with_empty_input = Task(title="Task", tags=None)  # Will default to []
```

### Special Character Search

The search functionality properly handles special characters by escaping them:

```python
# Search with special characters - these will be properly escaped
service = TaskService()

# Add tasks with special characters
task1 = service.add_task("Bug-fix: API issue", description="Handle API+errors properly")
task2 = service.add_task("Regular task", description="Normal task without special chars")

# Search for the special character pattern - will work correctly
results = service.search_tasks("API+errors")
# This will return the task with "API+errors" in the description
```

### Stable Sorting with Same Priority

When multiple tasks have the same priority, the system uses creation date as a secondary sort criterion:

```python
# Adding tasks with the same priority
task1 = Task(title="First high priority task", priority="high")
# Wait a moment to ensure different creation times
task2 = Task(title="Second high priority task", priority="high")
task3 = Task(title="Third high priority task", priority="high")

# When sorting by priority, tasks with the same priority will be ordered by creation date
tasks = [task3, task1, task2]  # Out of order by creation date
sorted_tasks = sorted(tasks, key=lambda t: (get_priority_value(t.priority), t.created_at))
# Result will be ordered by priority first, then by creation date for equal priorities
```

## Testing the Enhanced Features

Run the tests to verify the edge case handling functionality:

```bash
# Run unit tests for validation features
pytest tests/unit/test_invalid_priority_validation.py

# Run unit tests for tag handling
pytest tests/unit/test_empty_tags_handling.py

# Run unit tests for search with special characters
pytest tests/unit/test_special_char_escaping_search.py

# Run unit tests for stable sorting
pytest tests/unit/test_stable_sort_same_priority.py

# Run all tests
pytest
```

## Expected Output

When using the edge case handling features, you should see:

1. Clear error messages when entering invalid priority values
2. Proper handling of empty tags as empty lists []
3. Search functionality that works with special characters without errors
4. Consistent ordering when sorting tasks with the same priority
5. All original functionality preserved

Example output for invalid priority:
```
Error: Priority must be high/medium/low
Please enter a valid priority (high/medium/low):
```

Example output for empty tags:
```
Task created with empty tags list: []
```

Example output for special character search:
```
Searching for: API+errors
Found 1 matching task(s):
- [ID: 1] Bug-fix: API issue (high priority, incomplete)
```

Example output for stable sorting:
```
Tasks sorted by priority:
1. [ID: 1] High priority task (created first)
2. [ID: 2] High priority task (created second)
3. [ID: 3] Medium priority task
4. [ID: 4] Low priority task
```

## Troubleshooting

### Priority Validation Issues
- If you're getting validation errors, ensure you're using one of: "high", "medium", "low"
- Priority validation is case-sensitive

### Tag Handling Issues
- If tags aren't being stored properly, ensure they're provided as a list of strings
- Empty tag inputs will be converted to empty lists []

### Search Issues
- If search isn't working with special characters, verify that the search implementation properly escapes regex metacharacters
- Search is case-insensitive but requires exact substring matches after escaping

### Sort Issues
- If sorting with equal priorities isn't maintaining consistent order, check that creation dates are properly set and used as secondary sort criteria
- Default sort is by priority (high to low), with creation date as tiebreaker