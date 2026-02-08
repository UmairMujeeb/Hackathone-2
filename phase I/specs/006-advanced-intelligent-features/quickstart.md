# Quickstart: Advanced Intelligent Features

## Overview
Quickstart guide for implementing and using the advanced intelligent features (recurring tasks and due date reminders) in the Todo application.

## Prerequisites
- Python 3.13+
- UV package manager
- Completed intermediate features (priority, tags, search, filter, sort)

## Setup
1. Install dependencies:
   ```bash
   uv sync
   ```

2. Run the application:
   ```bash
   uv run python -m src.todo_app.main
   ```

## Using Advanced Features

### Creating Tasks with Due Dates
When adding a task, you can specify a due date in the format YYYY-MM-DD HH:MM.

### Creating Recurring Tasks
When adding a task, you can specify a recurrence pattern:
- Daily: "daily" or "every day"
- Weekly: "weekly" or "every week" or "every Monday"
- Monthly: "monthly" or "every month"
- Custom: "every X days" or "every X weeks"

### Setting Reminders
When adding a task, you can set one or more reminders as minutes before the due date.

## Development

### Extending the Task Model
The Task model has been extended with:
- `due_date`: datetime field for due dates
- `recurrence_rule`: string field for recurrence patterns
- `reminders`: list of reminder configurations

### Key Implementation Areas
1. `src/todo_app/models/task.py` - Extended Task model
2. `src/todo_app/services/task_service.py` - Recurrence and reminder logic
3. `src/todo_app/cli/interface.py` - Updated CLI for new features

## Testing
Run the tests to verify the advanced features:
```bash
# Run all tests
pytest

# Run specific tests for advanced features
pytest tests/unit/test_advanced_features.py
```

## Next Steps
- Implement timezone handling for due dates and reminders
- Add more sophisticated recurrence patterns
- Enhance the reminder notification system