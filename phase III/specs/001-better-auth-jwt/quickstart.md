# Quickstart Guide: Better Auth JWT Integration

## Overview
This guide explains how to set up and use the JWT-based authentication system with Better Auth on the frontend and FastAPI on the backend.

## Prerequisites
- Node.js 16+ for the frontend
- Python 3.11+ for the backend
- PostgreSQL database (Neon recommended)
- BETTER_AUTH_SECRET environment variable set on both frontend and backend

## Setting Up the Environment

### 1. Environment Variables
Set the following environment variables on both frontend and backend:

Frontend (.env.local):
```
NEXT_PUBLIC_BETTER_AUTH_URL=http://localhost:3000
BETTER_AUTH_SECRET=your-super-secret-key-here
NEXT_PUBLIC_SITE_URL=http://localhost:3000
```

Backend (.env):
```
BETTER_AUTH_SECRET=your-super-secret-key-here
DATABASE_URL=postgresql://username:password@localhost:5432/database_name
```

### 2. Install Dependencies

Frontend:
```bash
cd frontend
npm install better-auth @better-auth/node
```

Backend:
```bash
cd backend
pip install fastapi uvicorn pyjwt python-multipart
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

## Using the Authentication System

### 1. User Registration/Login
Users can register or log in using the Better Auth components on the frontend. Upon successful authentication, Better Auth will manage the user session.

### 2. Making Authenticated API Requests
The frontend API client automatically attaches the JWT token to all backend requests:

```typescript
// Example API call in frontend/lib/api.ts
import { getAuthClient } from './auth'; // hypothetical auth utility

const apiCall = async () => {
  const token = await getAuthClient().getToken(); // Gets JWT from Better Auth
  const response = await fetch('/api/users/me/tasks', {
    method: 'GET',
    headers: {
      'Authorization': `Bearer ${token}`,
      'Content-Type': 'application/json'
    }
  });
  
  return response.json();
};
```

### 3. Backend Token Verification
The backend automatically verifies JWT tokens using middleware:

```python
# Example in backend/src/dependencies/auth.py
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
import jwt
from src.models.user import User

security = HTTPBearer()

def verify_token(credentials: HTTPAuthorizationCredentials = Depends(security)):
    try:
        payload = jwt.decode(
            credentials.credentials, 
            settings.BETTER_AUTH_SECRET, 
            algorithms=["HS256"]
        )
        user_id: str = payload.get("user_id")
        if user_id is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Could not validate credentials"
            )
        return User(id=user_id, email=payload.get("email"))
    except jwt.JWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials"
        )
```

## Testing the System

### 1. Manual Testing
1. Register a new user via the frontend
2. Log in with the new user
3. Create a few tasks
4. Log out and register a second user
5. Verify that the second user cannot see the first user's tasks

### 2. API Testing
Test the API endpoints directly using curl or Postman:

```bash
# Get JWT token (after logging in via frontend)
curl -H "Authorization: Bearer YOUR_JWT_TOKEN" \
     http://localhost:8000/api/users/YOUR_USER_ID/tasks
```

## Troubleshooting

### Common Issues
1. **401 Unauthorized errors**: Check that BETTER_AUTH_SECRET is identical on frontend and backend
2. **Token not being attached**: Verify that the API client is properly retrieving and attaching the JWT
3. **Cross-origin issues**: Ensure CORS is properly configured between frontend and backend

### Debugging JWT Issues
- Use a JWT debugger like jwt.io to inspect token contents
- Verify the token is properly formatted with "Bearer " prefix
- Check that the token hasn't expired