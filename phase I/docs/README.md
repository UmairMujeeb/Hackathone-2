# Todo App Documentation

## Overview

The Todo App is a console-based todo application built with Python 3.13+. The application stores tasks in-memory using a list of dictionaries and provides core task management functionality with enhanced features for priority levels, tags, search, filter, and sort.

## Features

- Add, list, update, and delete tasks
- Set priority levels (high, medium, low) for tasks
- Add tags to tasks for better organization
- Search tasks by keyword in title, description, or tags
- Filter tasks by completion status, priority, or tags
- Sort tasks by priority, title, or creation date
- Clear feedback when search/filter returns no results

## Architecture

The application follows a clean architecture with separation of concerns:

- `models/` - Contains the Task model with priority, tags, and timestamp functionality
- `services/` - Business logic for task operations
- `cli/` - Console interface for user interaction
- `tests/` - Unit and integration tests

## API Endpoints

The application also provides a REST API with the following endpoints:

- `POST /tasks` - Create a new task
- `GET /tasks/{task_id}` - Get a specific task
- `PUT /tasks/{task_id}` - Update a specific task
- `PATCH /tasks/{task_id}/complete` - Mark a task as complete
- `PATCH /tasks/{task_id}/incomplete` - Mark a task as incomplete
- `DELETE /tasks/{task_id}` - Delete a specific task
- `GET /tasks` - List tasks with optional sorting and filtering
- `GET /tasks/search` - Search tasks by keyword with optional filtering

## Web Demo

The application is also available as a web demo using Pyodide. Visit the [web demo](./index.html) to try it in your browser.