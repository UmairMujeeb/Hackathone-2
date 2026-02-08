# API Endpoints: Task Filtering and Sorting

## GET /api/{user_id}/tasks

Retrieve tasks with optional filtering and sorting.

### Path Parameters
- `user_id` (string, required): The ID of the user whose tasks to retrieve

### Query Parameters
- `status` (optional): Filter by completion status
  - Values: `all`, `pending`, `completed`
  - Default: `all`
- `sort` (optional): Sort by field
  - Values: `created`, `title`, `due_date`
  - Default: `created` (newest first)

### Examples
```
# Get all tasks for user, sorted by creation date (newest first)
GET /api/user123/tasks

# Get only pending tasks, sorted by title (A-Z)
GET /api/user123/tasks?status=pending&sort=title

# Get completed tasks, sorted by creation date (oldest first)
GET /api/user123/tasks?status=completed&sort=created
```

### Response
```json
[
  {
    "id": 1,
    "title": "Sample task",
    "description": "Task description",
    "completed": false,
    "user_id": "user123",
    "created_at": "2023-01-01T00:00:00Z",
    "updated_at": "2023-01-01T00:00:00Z"
  }
]
```

### Error Responses
- `401 Unauthorized`: Invalid or missing JWT token
- `403 Forbidden`: User is not authorized to access these tasks
- `422 Unprocessable Entity`: Invalid query parameters
- `500 Internal Server Error`: Unexpected server error

## Other Task Endpoints

### POST /api/{user_id}/tasks
Create a new task for the specified user.

### GET /api/{user_id}/tasks/{task_id}
Get a specific task by ID.

### PUT /api/{user_id}/tasks/{task_id}
Update a specific task by ID.

### DELETE /api/{user_id}/tasks/{task_id}
Delete a specific task by ID.

### PATCH /api/{user_id}/tasks/{task_id}/complete
Toggle the completion status of a specific task.