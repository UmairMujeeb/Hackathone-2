# Todo App API Documentation

## Base URL

All API endpoints are relative to the application's base URL.

## Authentication

No authentication is required for the API.

## Common Response Format

Most endpoints return JSON responses with the following structure:

```json
{
  "id": 1,
  "title": "Sample task",
  "description": "A sample task description",
  "completed": false,
  "created_at": "2025-01-04T12:00:00.000000",
  "priority": "medium",
  "tags": ["sample", "test"]
}
```

## Endpoints

### Create a Task

`POST /tasks`

Create a new task with the specified properties.

#### Request Body

```json
{
  "title": "Task title",
  "description": "Task description",
  "priority": "medium",
  "tags": ["tag1", "tag2"],
  "completed": false
}
```

#### Response

Returns the created task with a 201 status code.

### Get a Task

`GET /tasks/{task_id}`

Get a specific task by its ID.

#### Response

Returns the task if found, or a 404 error if not found.

### Update a Task

`PUT /tasks/{task_id}`

Update a specific task's properties.

#### Request Body

```json
{
  "title": "Updated task title",
  "description": "Updated task description",
  "priority": "high",
  "tags": ["updated", "tag"],
  "completed": true
}
```

#### Response

Returns the updated task if found, or a 404 error if not found.

### Mark Task Complete

`PATCH /tasks/{task_id}/complete`

Mark a specific task as complete.

#### Response

Returns the updated task if found, or a 404 error if not found.

### Mark Task Incomplete

`PATCH /tasks/{task_id}/incomplete`

Mark a specific task as incomplete.

#### Response

Returns the updated task if found, or a 404 error if not found.

### Delete a Task

`DELETE /tasks/{task_id}`

Delete a specific task by its ID.

#### Response

Returns a success message if the task was deleted, or a 404 error if not found.

### List Tasks

`GET /tasks`

List all tasks with optional sorting and filtering.

#### Query Parameters

- `sort`: Field to sort by (priority, title, created_at) - default: created_at
- `order`: Sort direction (asc, desc) - default: desc
- `priority`: Filter by priority (high, medium, low)
- `status`: Filter by completion status (complete, incomplete)
- `tag`: Filter by tag

#### Response

Returns a list of tasks.

### Search Tasks

`GET /tasks/search`

Search tasks by keyword with optional filtering.

#### Query Parameters

- `q`: Search query string (required)
- `priority`: Filter by priority (high, medium, low)
- `status`: Filter by completion status (complete, incomplete)
- `tag`: Filter by tag

#### Response

Returns a list of matching tasks.