# Quickstart: Intermediate Features

## Overview

This quickstart guide demonstrates how to use the intermediate features of the Todo app: priorities & tags for task organization, search & filter for finding tasks, and sorting for organizing task views.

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

## Using Intermediate Features

### Creating Tasks with Priority and Tags

When you create a new task, you can now specify priority and tags:

1. From the main menu, select "Add Task"
2. Enter the task title
3. Enter the task description (optional)
4. When prompted, enter the priority level (high, medium, low; default is medium)
5. When prompted, enter tags as a comma-separated list (e.g., "work,urgent,meeting")

```python
# Example of creating a task programmatically
from models.task import Task

# Create a new task with priority and tags
task = Task(
    title="Complete project proposal",
    description="Finish the project proposal document",
    priority="high",
    tags=["work", "urgent", "proposal"]
)

# The task now has:
# - id: 1 (or next available ID)
# - title: "Complete project proposal"
# - description: "Finish the project proposal document"
# - completed: False (default)
# - created_at: Current datetime (automatically set)
# - priority: "high"
# - tags: ["work", "urgent", "proposal"]
# - due_date: None (default, can be set later)
```

### Searching and Filtering Tasks

The app provides powerful search and filtering capabilities:

1. From the main menu, select "Search & Filter Tasks"
2. Enter a search term to find tasks containing the term in title, description, or tags
3. Apply filters by completion status, priority, or tags
4. The system will return tasks that match your search terms and filters

### Sorting Tasks

You can sort your tasks by different criteria:

1. When viewing tasks, you'll be prompted to select a sort method
2. Options include: priority (high to low), alphabetical by title, or by creation date
3. The default sort is by creation date (most recent first)

## Viewing Task Information

```python
# Access the enhanced properties
print(f"Task ID: {task.id}")
print(f"Task Title: {task.title}")
print(f"Task Description: {task.description}")
print(f"Completed: {task.completed}")
print(f"Created At: {task.created_at}")
print(f"Priority: {task.priority}")
print(f"Tags: {', '.join(task.tags)}")
if task.due_date:
    print(f"Due Date: {task.due_date}")
```

## Testing the Enhanced Features

Run the tests to verify the intermediate features functionality:

```bash
# Run unit tests
pytest tests/unit/test_task_priority_tags.py

# Run integration tests
pytest tests/integration/test_search_filter.py

# Run all tests
pytest
```

## Expected Output

When using the intermediate features, you should see:

1. Tasks created with specified priority and tags
2. Search results that match keywords in title, description, or tags
3. Filtered task lists based on your criteria
4. Tasks sorted according to your selected method
5. All original functionality preserved

Example output:
```
Task ID: 1
Task Title: Complete project proposal
Task Description: Finish the project proposal document
Completed: False
Created At: 2025-01-04 10:30:00.123456
Priority: high
Tags: work, urgent, proposal
```

## Troubleshooting

### Priority Issues
- If priority is not accepted, ensure you're using one of: "high", "medium", "low"
- Priority is case-sensitive

### Tag Issues
- If tags are not saved, ensure they're comma-separated without spaces
- Empty tags will be ignored

### Search Issues
- Search is case-insensitive but requires exact substring matches
- Search looks in title, description, and tags fields

### Sort Issues
- If sorting doesn't work as expected, check that tasks have valid priority values
- Default sort is by creation date (most recent first)