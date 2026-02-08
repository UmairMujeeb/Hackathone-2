# Quickstart Guide: Task CRUD Operations

## Overview
This guide explains how to set up and use the Task CRUD Operations feature with proper user authentication and ownership enforcement.

## Prerequisites
- Node.js 16+ for the frontend
- Python 3.11+ for the backend
- PostgreSQL database (Neon recommended)
- BETTER_AUTH_SECRET environment variable set on both frontend and backend
- Completed authentication setup from Spec 1 (Better Auth + JWT)

## Setting Up the Environment

### 1. Environment Variables
Ensure the following environment variables are set from Spec 1:

Frontend (.env.local):
```
NEXT_PUBLIC_BETTER_AUTH_URL=http://localhost:3000
BETTER_AUTH_SECRET=your-super-secret-key-here
NEXT_PUBLIC_SITE_URL=http://localhost:3000
NEXT_PUBLIC_API_BASE_URL=http://localhost:8000
```

Backend (.env):
```
BETTER_AUTH_SECRET=your-super-secret-key-here
DATABASE_URL=postgresql://username:password@localhost:5432/database_name
```

### 2. Install Dependencies

Backend (if not already installed):
```bash
cd backend
pip install fastapi uvicorn pyjwt python-multipart python-dotenv passlib[bcrypt] bcrypt sqlalchemy sqlmodel psycopg2-binary
```

Frontend (if not already installed):
```bash
cd frontend
npm install better-auth @better-auth/node next-auth react react-dom next
```

## Running the Application

### 1. Start the Backend
```bash
cd backend
uvicorn src.main:app --reload --port 8000
```

### 2. Start the Frontend
```bash
cd frontend
npm run dev
```

## Using the Task Management System

### 1. User Authentication
Users must be authenticated to access task management features. The authentication system from Spec 1 handles user sessions and JWT tokens.

### 2. Creating Tasks
Users can create tasks through the frontend UI or directly via API:

```typescript
// Example API call to create a task
const createTask = async (taskData: { title: string; description?: string; completed?: boolean }) => {
  const response = await apiClient.post(`/api/${userId}/tasks`, taskData);
  return response;
};
```

### 3. Viewing Tasks
Users can view their own tasks only:

```typescript
// Example API call to get user's tasks
const getUserTasks = async () => {
  const response = await apiClient.get(`/api/${userId}/tasks`);
  return response;
};
```

### 4. Updating and Deleting Tasks
Users can only update or delete tasks they own:

```typescript
// Example API call to update a task
const updateTask = async (taskId: number, taskData: Partial<Task>) => {
  const response = await apiClient.put(`/api/${userId}/tasks/${taskId}`, taskData);
  return response;
};

// Example API call to delete a task
const deleteTask = async (taskId: number) => {
  const response = await apiClient.delete(`/api/${userId}/tasks/${taskId}`);
  return response;
};
```

## Backend Task Operations

### 1. Task Model
The backend uses SQLModel for the Task entity with proper validation:

```python
class Task(TaskBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str = Field(min_length=1, max_length=200)
    description: Optional[str] = Field(default=None, max_length=1000)
    completed: bool = Field(default=False)
    user_id: str = Field(foreign_key="users.id")
```

### 2. Ownership Enforcement
All backend endpoints verify that the authenticated user matches the task owner:

```python
# Example ownership check
current_user = get_current_user()
if task.user_id != current_user.id:
    raise HTTPException(status_code=403, detail="Forbidden")
```

## Testing the System

### 1. Manual Testing
1. Log in as User A
2. Create several tasks
3. Log in as User B
4. Verify that User B cannot see User A's tasks
5. Verify that User B cannot modify or delete User A's tasks

### 2. API Testing
Test the API endpoints directly using curl or Postman:

```bash
# Create a task (with valid JWT token)
curl -X POST \
  -H "Authorization: Bearer YOUR_JWT_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"title": "Test Task", "description": "Test Description"}' \
  http://localhost:8000/api/YOUR_USER_ID/tasks

# Get user's tasks (with valid JWT token)
curl -H "Authorization: Bearer YOUR_JWT_TOKEN" \
  http://localhost:8000/api/YOUR_USER_ID/tasks
```

## Troubleshooting

### Common Issues
1. **403 Forbidden errors**: Check that the user_id in the URL matches the authenticated user
2. **401 Unauthorized errors**: Verify that BETTER_AUTH_SECRET is identical on frontend and backend and that JWT tokens are valid
3. **Validation errors**: Ensure task titles are 1-200 characters and descriptions are ≤1000 characters
4. **Database connection issues**: Verify DATABASE_URL is properly configured

### Debugging Ownership Issues
- Verify that the JWT token contains the correct user_id
- Check that the user_id in the API path matches the authenticated user
- Confirm that the task's user_id matches the authenticated user when performing operations