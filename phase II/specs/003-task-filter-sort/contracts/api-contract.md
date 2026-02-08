# API Contract: Task Filtering and Sorting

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

### 1. Get Filtered and Sorted User Tasks
```
GET /api/{user_id}/tasks
Headers:
Authorization: Bearer {jwt_token}

Query Parameters:
- status (optional): "all" | "pending" | "completed" (default: "all")
- sort (optional): "created" | "title" | "due_date" (default: "created", descending for dates, ascending for title)

Valid Combinations:
- No params: All tasks, sorted by created date (newest first)
- ?status=pending: Only incomplete tasks, sorted by created date (newest first)
- ?status=completed: Only completed tasks, sorted by created date (newest first)
- ?status=all: All tasks (same as no param), sorted by created date (newest first)
- ?sort=title: All tasks, sorted by title (A to Z)
- ?sort=created: All tasks, sorted by created date (newest first) (same as no param)
- ?status=pending&sort=title: Only pending tasks, sorted by title (A to Z)
- ?status=completed&sort=title: Only completed tasks, sorted by title (A to Z)
- ?status=pending&sort=created: Only pending tasks, sorted by created date (newest first)
- ?status=completed&sort=created: Only completed tasks, sorted by created date (newest first)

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
  ...
]

Error Responses:
401: {"detail": "Unauthorized"}
403: {"detail": "Forbidden - Cannot access another user's tasks"}
422: {"detail": "Invalid value for query parameter 'status': 'invalid_value'. Valid values are: all, pending, completed."}
```

## Request Validation

### Status Parameter Validation
- Valid values: "all", "pending", "completed" (case-sensitive)
- Default: "all" if not provided
- Error: 422 Unprocessable Entity with descriptive message if invalid

### Sort Parameter Validation
- Valid values: "created", "title", "due_date" (case-sensitive)
- Default: "created" if not provided (descending for dates, ascending for title)
- Error: 422 Unprocessable Entity with descriptive message if invalid
- Special handling: If sort=due_date but due_date column doesn't exist, return 400 with message "Sorting by due_date is not supported yet (column missing)"

## Response Format

### Success Response (200 OK)
Array of task objects with consistent structure:
```
[
  {
    "id": integer,
    "title": string,
    "description": string | null,
    "completed": boolean,
    "user_id": string,
    "created_at": ISO 8601 timestamp,
    "updated_at": ISO 8601 timestamp
  },
  ...
]
```

### Error Responses

#### 401 Unauthorized
```
{
  "detail": "Unauthorized"
}
```

#### 403 Forbidden
```
{
  "detail": "Forbidden - Cannot access another user's tasks"
}
```

#### 404 Not Found
```
{
  "detail": "Not Found"
}
```

#### 422 Unprocessable Entity (for invalid query parameters)
```
{
  "detail": "Invalid value for query parameter '[param_name]': '[invalid_value]'. Valid values are: [valid_values]."
}
```

#### 400 Bad Request (for unsupported features like due_date sorting)
```
{
  "detail": "Sorting by due_date is not supported yet (column missing)"
}
```

## Ownership Enforcement

All endpoints enforce that the authenticated user (from JWT) matches the user_id in the path parameter. If these don't match, a 403 Forbidden response is returned.

## Validation Rules

### Input Validation
- Status parameter: Must be one of "all", "pending", "completed"
- Sort parameter: Must be one of "created", "title", "due_date"
- User ID: Must match authenticated user
- Task ID: Must exist and belong to the user

### Business Logic Validation
- Users can only access tasks that belong to them
- Invalid query parameters result in 422 responses with clear error messages
- Combining status and sort parameters works correctly together
- Default behavior maintained when no parameters provided
- Due date sorting returns 400 when field doesn't exist