# Authentication Flow Documentation

## Overview
This document describes the authentication flow implemented using Better Auth on the frontend and JWT verification on the FastAPI backend.

## Architecture
```
Frontend (Next.js + Better Auth) → JWT issuance → API calls with Bearer token → 
FastAPI middleware verification → user_id extraction → task data filtering
```

## Flow Diagram
1. User registers/logs in via Better Auth on the frontend
2. Better Auth manages the session and provides JWT tokens
3. Frontend API client automatically retrieves JWT from Better Auth session
4. All API requests automatically include Authorization: Bearer <token> header
5. FastAPI backend verifies JWT using PyJWT and shared BETTER_AUTH_SECRET
6. User ID is extracted from verified JWT
7. All task-related operations are filtered by the authenticated user's ID

## Frontend Responsibilities
- User registration and login via Better Auth
- Session management through Better Auth
- Automatic JWT retrieval for API calls
- Attaching Authorization header to all backend requests
- Handling expired/invalid token responses

## Backend Responsibilities
- JWT verification using PyJWT
- Extracting user_id from verified JWT
- Rejecting requests with invalid/missing/expired tokens (401)
- Filtering task operations by authenticated user_id
- Providing protected endpoints that require valid JWT

## Shared Configuration
- BETTER_AUTH_SECRET environment variable (identical on both sides)
- JWT format with user_id and email in payload
- Authorization: Bearer <token> header transmission

## Security Guarantees
- Complete user isolation: Users can only access their own tasks
- Stateless authentication: No server-side session storage
- Secure token transmission: Always via Authorization header
- Consistent verification: Same secret used on both frontend and backend
- Proper error handling: 401 responses for invalid tokens without information leakage

## Implementation Tasks
- [ ] Better Auth configured with JWT plugin enabled on frontend
- [ ] Frontend API client automatically attaches Authorization header
- [ ] FastAPI includes middleware to verify JWT tokens
- [ ] All task endpoints filter operations by authenticated user_id
- [ ] Shared secret (BETTER_AUTH_SECRET) used identically on both sides
- [ ] End-to-end testing confirms user A cannot access user B's tasks
- [ ] No manual token handling required in application code