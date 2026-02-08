# Quickstart: Enhanced Task Model

## Overview

This quickstart guide demonstrates how to use the enhanced Task model with auto-generated IDs, creation timestamps, and default completion status.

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

## Creating Tasks with Enhanced Model

### Basic Task Creation

When you create a new task, the system automatically:

1. Assigns a unique incremental ID starting from 1
2. Sets the creation timestamp to the current datetime
3. Defaults the completion status to False

```python
from models.task import Task

# Create a new task
task = Task(title="My First Task", description="This is my first task")

# The task now has:
# - id: 1 (or next available ID)
# - title: "My First Task"
# - description: "This is my first task"
# - completed: False (default)
# - created_at: Current datetime (automatically set)
```

### Creating Multiple Tasks

```python
from models.task import Task

# Create multiple tasks
task1 = Task(title="First Task", description="This is the first task")
task2 = Task(title="Second Task", description="This is the second task")
task3 = Task(title="Third Task", description="This is the third task")

# Each task will have:
# - task1.id == 1
# - task2.id == 2
# - task3.id == 3
# All with completed=False and appropriate created_at timestamps
```

## Viewing Task Information

```python
# Access the enhanced properties
print(f"Task ID: {task.id}")
print(f"Task Title: {task.title}")
print(f"Task Description: {task.description}")
print(f"Completed: {task.completed}")
print(f"Created At: {task.created_at}")
print(f"Created At (ISO): {task.created_at.isoformat()}")
```

## Marking Tasks Complete

```python
# Mark a task as complete
task.completed = True

# Verify the status change
print(f"Task completed status: {task.completed}")  # True
```

## Testing the Enhanced Features

Run the tests to verify the enhanced Task model functionality:

```bash
# Run unit tests
pytest tests/unit/test_task.py

# Run integration tests
pytest tests/integration/test_task_storage.py
```

## Expected Output

When creating tasks, you should see:

1. Sequential IDs starting from 1
2. Current timestamp for created_at field
3. Default completed=False status
4. All original functionality preserved

Example output:
```
Task ID: 1
Task Title: Sample Task
Task Description: This is a sample task
Completed: False
Created At: 2025-01-04 10:30:00.123456
```

## Troubleshooting

### ID Generation Issues
- If IDs are not sequential, ensure you're creating tasks in the same application session
- IDs reset to 1 on application restart (this is expected behavior for in-memory storage)

### Timestamp Issues
- If timestamps are not current, verify your system time is correct
- The created_at field is set only once when the task is created

### Default Status Issues
- If new tasks are not defaulting to completed=False, check the Task model implementation
- The completed field should default to False for all new tasks