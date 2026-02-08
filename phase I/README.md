# Todo App

A console-based todo application with enhanced task management features including priority levels, tags, search, filter, and sort capabilities.

## Features

- Add, list, update, and delete tasks
- Set priority levels (high, medium, low) for tasks
- Add tags to tasks for better organization
- Search tasks by keyword in title, description, or tags
- Filter tasks by completion status, priority, or tags
- Sort tasks by priority, title, or creation date
- Clear feedback when search/filter returns no results

## Prerequisites

- Python 3.13+
- UV package manager

## Setup

1. Clone the repository:
   ```bash
   git clone https://github.com/UmairMujeeb/Evolution-of-Todo.git
   cd Evolution-of-Todo
   ```

2. Install dependencies using UV:
   ```bash
   uv sync
   ```

3. Run the application:
   ```bash
   uv run python -m src.todo_app.main
   ```

## Usage

The application provides a console interface for managing your tasks. You can:

- Add new tasks with titles, descriptions, priority levels, and tags
- List all tasks with their status and properties
- Update existing tasks
- Delete tasks
- Mark tasks as complete or incomplete
- Search and filter tasks
- Sort tasks by different criteria

## Architecture

The application follows a clean architecture with separation of concerns:

- `models/` - Contains the Task model with priority, tags, and timestamp functionality
- `services/` - Business logic for task operations
- `cli/` - Console interface for user interaction
- `tests/` - Unit and integration tests

## Testing

Run the tests using pytest:

```bash
# Run all tests
pytest

# Run unit tests
pytest tests/unit/

# Run integration tests
pytest tests/integration/
```

## Development

This project follows a spec-driven development approach. All code is generated from specifications using Qwen AI. The implementation follows test-first principles with comprehensive test coverage.