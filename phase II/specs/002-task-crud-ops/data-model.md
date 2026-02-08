# Data Model: Task CRUD Operations

## Entities

### Task
Represents a user's task in the system.

**Fields:**
- `id` (int): Primary key, auto-incrementing integer identifier for the task
- `title` (str): Title of the task (required, 1-200 characters)
- `description` (str): Detailed description of the task (optional, max 1000 characters)
- `completed` (bool): Whether the task is completed (default: false)
- `user_id` (str): Foreign key reference to the User who owns this task
- `created_at` (datetime): When the task was created (auto-populated)
- `updated_at` (datetime): When the task was last updated (auto-populated)

**Validation Rules:**
- `title` is required and must be between 1-200 characters
- `description` is optional and must be no more than 1000 characters if provided
- `completed` defaults to false
- `user_id` must reference a valid User ID

**Relationships:**
- Belongs to one User (owner)
- A User can own many Tasks

### User (Reference)
Represents an authenticated user in the system (managed by Better Auth).

**Fields:**
- `id` (str): Unique identifier for the user (managed by Better Auth)
- `email` (str): User's email address (managed by Better Auth)
- `name` (str): User's name (managed by Better Auth)
- `created_at` (datetime): When the user account was created (managed by Better Auth)

**Notes:**
- The User entity is managed automatically by Better Auth
- Fields are read-only from the application's perspective
- Authentication is handled through Better Auth's session/JWT mechanism

## Database Schema

### Tasks Table
```
CREATE TABLE tasks (
  id SERIAL PRIMARY KEY,
  title VARCHAR(200) NOT NULL,
  description TEXT,
  completed BOOLEAN DEFAULT FALSE,
  user_id VARCHAR(255) NOT NULL REFERENCES users(id),
  created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
  updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Indexes for efficient querying
CREATE INDEX idx_tasks_user_id ON tasks(user_id);
CREATE INDEX idx_tasks_completed ON tasks(completed);
```

## API Request/Response Models

### Task Creation Request
```
{
  "title": "string (required, 1-200 characters)",
  "description": "string (optional, max 1000 characters)",
  "completed": "boolean (optional, default: false)"
}
```

### Task Response
```
{
  "id": "integer",
  "title": "string",
  "description": "string",
  "completed": "boolean",
  "user_id": "string",
  "created_at": "timestamp",
  "updated_at": "timestamp"
}
```

### Task Update Request
```
{
  "title": "string (optional, 1-200 characters)",
  "description": "string (optional, max 1000 characters)",
  "completed": "boolean (optional)"
}
```

### Task List Response
```
[
  {
    "id": "integer",
    "title": "string",
    "description": "string",
    "completed": "boolean",
    "user_id": "string",
    "created_at": "timestamp",
    "updated_at": "timestamp"
  },
  ...
]
```

## SQLModel Class Definition

```python
from sqlmodel import SQLModel, Field, create_engine, Session
from typing import Optional
from datetime import datetime
from sqlalchemy import Column, DateTime, func

class TaskBase(SQLModel):
    title: str = Field(min_length=1, max_length=200)
    description: Optional[str] = Field(default=None, max_length=1000)
    completed: bool = Field(default=False)
    user_id: str = Field(foreign_key="users.id")


class Task(TaskBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    created_at: datetime = Field(default_factory=datetime.utcnow, sa_column=Column(DateTime(timezone=True), server_default=func.now()))
    updated_at: datetime = Field(default_factory=datetime.utcnow, sa_column=Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now()))
```

## Validation Rules

### Input Validation
- Title: Required, 1-200 characters
- Description: Optional, 0-1000 characters
- Completed: Boolean, defaults to false
- User ID: Required, must match authenticated user

### Business Logic Validation
- Users can only access tasks that belong to them
- Users cannot modify or delete tasks that don't belong to them
- Task ownership cannot be transferred between users