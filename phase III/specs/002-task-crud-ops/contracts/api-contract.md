# API Contract: Task CRUD Operations

## Base URL
```
https://api.example.com (production)
http://localhost:8000 (development)
```

## Authentication
All endpoints require a valid JWT token in the Authorization header:
```
Authorization: Bearer {jwt_token}
```

## API Endpoints

### 1. Create Task
```
POST /api/{user_id}/tasks
Content-Type: application/json
Headers:
Authorization: Bearer {jwt_token}

Request Body:
{
  "title": "New Task Title",
  "description": "Optional task description",
  "completed": false
}

Response (201 Created):
{
  "id": 123,
  "title": "New Task Title",
  "description": "Optional task description",
  "completed": false,
  "user_id": "user-uuid-string",
  "created_at": "2026-01-20T10:00:00Z",
  "updated_at": "2026-01-20T10:00:00Z"
}

Error Responses:
401: {"detail": "Unauthorized"}
403: {"detail": "Forbidden - Cannot create tasks for another user"}
422: Validation error (e.g., title too long)
```

### 2. Get User's Tasks
```
GET /api/{user_id}/tasks
Headers:
Authorization: Bearer {jwt_token}

Response (200 OK):
[
  {
    "id": 123,
    "title": "Task Title",
    "description": "Task description",
    "completed": false,
    "user_id": "user-uuid-string",
    "created_at": "2026-01-20T10:00:00Z",
    "updated_at": "2026-01-20T10:00:00Z"
  },
  {
    "id": 124,
    "title": "Another Task",
    "description": "Another task description",
    "completed": true,
    "user_id": "user-uuid-string",
    "created_at": "2026-01-20T11:00:00Z",
    "updated_at": "2026-01-20T12:00:00Z"
  }
]

Error Responses:
401: {"detail": "Unauthorized"}
403: {"detail": "Forbidden - Cannot access another user's tasks"}
```

### 3. Get Specific Task
```
GET /api/{user_id}/tasks/{task_id}
Headers:
Authorization: Bearer {jwt_token}

Response (200 OK):
{
  "id": 123,
  "title": "Task Title",
  "description": "Task description",
  "completed": false,
  "user_id": "user-uuid-string",
  "created_at": "2026-01-20T10:00:00Z",
  "updated_at": "2026-01-20T10:00:00Z"
}

Error Responses:
401: {"detail": "Unauthorized"}
403: {"detail": "Forbidden - Cannot access another user's tasks"}
404: {"detail": "Task not found"}
```

### 4. Update Task
```
PUT /api/{user_id}/tasks/{task_id}
Content-Type: application/json
Headers:
Authorization: Bearer {jwt_token}

Request Body:
{
  "title": "Updated Task Title",
  "description": "Updated task description",
  "completed": true
}

Response (200 OK):
{
  "id": 123,
  "title": "Updated Task Title",
  "description": "Updated task description",
  "completed": true,
  "user_id": "user-uuid-string",
  "created_at": "2026-01-20T10:00:00Z",
  "updated_at": "2026-01-20T15:00:00Z"
}

Error Responses:
401: {"detail": "Unauthorized"}
403: {"detail": "Forbidden - Cannot access another user's tasks"}
404: {"detail": "Task not found"}
422: Validation error
```

### 5. Delete Task
```
DELETE /api/{user_id}/tasks/{task_id}
Headers:
Authorization: Bearer {jwt_token}

Response (204 No Content): Empty response body

Error Responses:
401: {"detail": "Unauthorized"}
403: {"detail": "Forbidden - Cannot access another user's tasks"}
404: {"detail": "Task not found"}
```

### 6. Toggle Task Completion Status
```
PATCH /api/{user_id}/tasks/{task_id}/complete
Content-Type: application/json
Headers:
Authorization: Bearer {jwt_token}

Request Body:
{
  "completed": true
}

Response (200 OK):
{
  "id": 123,
  "title": "Task Title",
  "description": "Task description",
  "completed": true,
  "user_id": "user-uuid-string",
  "created_at": "2026-01-20T10:00:00Z",
  "updated_at": "2026-01-20T16:00:00Z"
}

Error Responses:
401: {"detail": "Unauthorized"}
403: {"detail": "Forbidden - Cannot access another user's tasks"}
404: {"detail": "Task not found"}
422: Validation error
```

## Error Responses

For all endpoints, the following error responses apply:

- `401 Unauthorized`: Missing, invalid, or expired JWT token
- `403 Forbidden`: Valid token but attempting to access another user's resources
- `404 Not Found`: Requested resource does not exist
- `422 Unprocessable Entity`: Request validation failed
- `500 Internal Server Error`: Unexpected server error

## Ownership Enforcement

All endpoints enforce that the authenticated user (from JWT) matches the user_id in the path parameter. If these don't match, a 403 Forbidden response is returned.

## Validation Rules

- Title: Required, 1-200 characters
- Description: Optional, 0-1000 characters
- Completed: Boolean value
- User ID: Must match authenticated user
- Task ID: Must exist and belong to the user