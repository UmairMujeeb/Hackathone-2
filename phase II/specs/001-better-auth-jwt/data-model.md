# Data Model: Better Auth JWT Integration

## Entities

### User
Represents an authenticated user in the system.

**Fields:**
- `id` (string): Unique identifier for the user (managed by Better Auth)
- `email` (string): User's email address (managed by Better Auth)
- `name` (string): User's name (managed by Better Auth)
- `created_at` (timestamp): When the user account was created (managed by Better Auth)

**Notes:**
- The User entity is managed automatically by Better Auth
- Fields are read-only from the application's perspective
- Authentication is handled through Better Auth's session/JWT mechanism

### Task
Represents a task entity owned by a specific user.

**Fields:**
- `id` (string): Unique identifier for the task
- `title` (string): Title of the task
- `description` (string): Detailed description of the task (optional)
- `completed` (boolean): Whether the task is completed
- `owner_user_id` (string): Reference to the User who owns this task
- `created_at` (timestamp): When the task was created
- `updated_at` (timestamp): When the task was last updated

**Validation Rules:**
- `title` is required and must be between 1-255 characters
- `owner_user_id` must reference a valid User ID
- `completed` defaults to false

**Relationships:**
- Belongs to one User (owner)
- A User can own many Tasks

## JWT Payload Structure

### Claims
When JWT tokens are issued, they will contain the following claims:

- `user_id` (string): The unique identifier of the authenticated user
- `email` (string): The email address of the authenticated user
- `exp` (integer): Unix timestamp for token expiration
- `iat` (integer): Unix timestamp for token issuance time

## API Request/Response Models

### Task Creation Request
```
{
  "title": "string (required)",
  "description": "string (optional)",
  "completed": "boolean (optional, default: false)"
}
```

### Task Response
```
{
  "id": "string",
  "title": "string",
  "description": "string",
  "completed": "boolean",
  "owner_user_id": "string",
  "created_at": "timestamp",
  "updated_at": "timestamp"
}
```

### JWT Token Response
```
{
  "access_token": "string (JWT token)",
  "token_type": "string (Bearer)"
}
```

## Database Schema Considerations

### Tasks Table
```
tasks (
  id: string (primary key),
  title: string (not null),
  description: string,
  completed: boolean (not null, default: false),
  owner_user_id: string (foreign key to users.id),
  created_at: timestamp (not null, default: now()),
  updated_at: timestamp (not null, default: now())
)
```

### Users Table
The users table is managed automatically by Better Auth and includes:
- id: string (primary key)
- email: string (unique, not null)
- name: string
- created_at: timestamp