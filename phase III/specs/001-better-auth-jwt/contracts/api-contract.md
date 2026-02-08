# API Contract: Better Auth JWT Integration

## Authentication Flow

### 1. User Registration
```
POST /api/auth/register
Content-Type: application/json

Request:
{
  "email": "user@example.com",
  "password": "securePassword123",
  "name": "John Doe"
}

Response (200):
{
  "id": "user-id-string",
  "email": "user@example.com",
  "name": "John Doe",
  "created_at": "2026-01-20T10:00:00Z"
}
```

### 2. User Login
```
POST /api/auth/login
Content-Type: application/json

Request:
{
  "email": "user@example.com",
  "password": "securePassword123"
}

Response (200):
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

### 3. JWT Token Retrieval (from Better Auth session)
```
GET /api/auth/token
Headers:
Authorization: Bearer {existing_session_token}

Response (200):
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

## Protected Task Endpoints

All the following endpoints require a valid JWT token in the Authorization header:

```
Authorization: Bearer {jwt_token}
```

### 1. Create Task
```
POST /api/users/{user_id}/tasks
Content-Type: application/json
Headers:
Authorization: Bearer {jwt_token}

Request:
{
  "title": "New Task",
  "description": "Task description",
  "completed": false
}

Response (201):
{
  "id": "task-id-string",
  "title": "New Task",
  "description": "Task description",
  "completed": false,
  "owner_user_id": "user-id-string",
  "created_at": "2026-01-20T10:00:00Z",
  "updated_at": "2026-01-20T10:00:00Z"
}

Error Responses:
401: {"detail": "Unauthorized"}
422: Validation error
```

### 2. Get User's Tasks
```
GET /api/users/{user_id}/tasks
Headers:
Authorization: Bearer {jwt_token}

Response (200):
[
  {
    "id": "task-id-string",
    "title": "Task 1",
    "description": "Description 1",
    "completed": false,
    "owner_user_id": "user-id-string",
    "created_at": "2026-01-20T10:00:00Z",
    "updated_at": "2026-01-20T10:00:00Z"
  },
  ...
]

Error Responses:
401: {"detail": "Unauthorized"}
403: {"detail": "Forbidden - Cannot access another user's tasks"}
```

### 3. Get Specific Task
```
GET /api/users/{user_id}/tasks/{task_id}
Headers:
Authorization: Bearer {jwt_token}

Response (200):
{
  "id": "task-id-string",
  "title": "Task Title",
  "description": "Task description",
  "completed": false,
  "owner_user_id": "user-id-string",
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
PUT /api/users/{user_id}/tasks/{task_id}
Content-Type: application/json
Headers:
Authorization: Bearer {jwt_token}

Request:
{
  "title": "Updated Task Title",
  "description": "Updated description",
  "completed": true
}

Response (200):
{
  "id": "task-id-string",
  "title": "Updated Task Title",
  "description": "Updated description",
  "completed": true,
  "owner_user_id": "user-id-string",
  "created_at": "2026-01-20T10:00:00Z",
  "updated_at": "2026-01-20T11:00:00Z"
}

Error Responses:
401: {"detail": "Unauthorized"}
403: {"detail": "Forbidden - Cannot access another user's tasks"}
404: {"detail": "Task not found"}
422: Validation error
```

### 5. Delete Task
```
DELETE /api/users/{user_id}/tasks/{task_id}
Headers:
Authorization: Bearer {jwt_token}

Response (204): No content

Error Responses:
401: {"detail": "Unauthorized"}
403: {"detail": "Forbidden - Cannot access another user's tasks"}
404: {"detail": "Task not found"}
```

### 6. Toggle Task Completion
```
PATCH /api/users/{user_id}/tasks/{task_id}/toggle
Content-Type: application/json
Headers:
Authorization: Bearer {jwt_token}

Request:
{
  "completed": true
}

Response (200):
{
  "id": "task-id-string",
  "title": "Task Title",
  "description": "Task description",
  "completed": true,
  "owner_user_id": "user-id-string",
  "created_at": "2026-01-20T10:00:00Z",
  "updated_at": "2026-01-20T11:00:00Z"
}

Error Responses:
401: {"detail": "Unauthorized"}
403: {"detail": "Forbidden - Cannot access another user's tasks"}
404: {"detail": "Task not found"}
422: Validation error
```

## Error Responses

For all protected endpoints, the following error responses apply:

- `401 Unauthorized`: Missing, invalid, or expired JWT token
- `403 Forbidden`: Valid token but attempting to access another user's resources
- `404 Not Found`: Requested resource does not exist
- `422 Unprocessable Entity`: Request validation failed
- `500 Internal Server Error`: Unexpected server error

## JWT Token Structure

The JWT tokens issued by Better Auth and verified by the backend will contain:

Header:
```
{
  "alg": "HS256",
  "typ": "JWT"
}
```

Payload:
```
{
  "user_id": "user-id-string",
  "email": "user@example.com",
  "exp": 1642723200,
  "iat": 1642636800
}
```

The tokens will be signed using the BETTER_AUTH_SECRET shared between frontend and backend.