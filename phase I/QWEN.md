# QWEN.md - Instructions for using Qwen with this project

This file contains instructions and context for the Qwen AI assistant when working on this project.

## Project Context

This is a console-based todo application built with Python 3.13+. The application stores tasks in-memory using a list of dictionaries and provides core task management functionality with enhanced features for priority levels, tags, search, filter, and sort.

## Key Features

- Auto-generated unique incremental IDs starting from 1
- Automatic creation timestamp setting to current datetime
- Default completed status set to False for new tasks
- Priority levels (high, medium, low) with validation
- Tagging system for tasks (list of strings)
- Search functionality with special character escaping
- Filter functionality by status, priority, or tags
- Sort functionality with stable sorting for equal values

## Architecture

- `src/todo_app/models/task.py` - Enhanced Task model with priority, tags, and timestamp
- `src/todo_app/services/task_service.py` - Business logic for task operations
- `src/todo_app/cli/interface.py` - Console interface for user interaction
- `src/todo_app/storage/` - In-memory storage implementation
- `tests/` - Unit and integration tests

## Development Guidelines

- Follow the test-first approach (TDD)
- Maintain clean code practices and separation of concerns
- All code must be generated from specifications
- Use in-memory storage with list of dictionaries
- Implement proper validation for all inputs
- Provide clear feedback for edge cases like no results from search/filter