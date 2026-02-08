# Implementation Plan: Task CRUD Operations

**Branch**: `002-task-crud-ops` | **Date**: 2026-01-20 | **Spec**: [link to spec](./spec.md)
**Input**: Feature specification from `/specs/002-task-crud-ops/spec.md`

**Note**: This template is filled in by the `/sp.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

This plan outlines the implementation of full Create, Read, Update, Delete, and Toggle Complete operations for tasks in the Hackathon Phase 2 Todo Full-Stack Web Application. The solution will ensure every task is associated with an authenticated user via JWT user_id, expose RESTful API endpoints under /api/{user_id}/tasks that enforce ownership filtering, provide a responsive frontend UI in Next.js, and store tasks persistently in Neon Serverless PostgreSQL using SQLModel ORM. The implementation will follow strict user ownership and data isolation principles to prevent cross-user data access.

## Technical Context

**Language/Version**: Python 3.11 (backend), JavaScript/TypeScript (frontend Next.js)
**Primary Dependencies**: FastAPI (backend), Next.js (frontend), SQLModel (ORM), Neon PostgreSQL (database), Tailwind CSS (styling)
**Storage**: PostgreSQL (Neon database) - tasks table with user_id foreign key to users table managed by Better Auth
**Testing**: pytest (backend), Jest/React Testing Library (frontend)
**Target Platform**: Web application (Next.js frontend + FastAPI backend)
**Project Type**: Web application (monorepo with separate frontend and backend)
**Performance Goals**: Sub-second API response times for CRUD operations, responsive UI with <100ms interaction feedback
**Constraints**: Must use JWT authentication from Spec 1, SQLModel ORM for database operations, Tailwind CSS for responsive UI, task validation (title 1-200 chars, description ≤1000 chars)
**Scale/Scope**: Support multiple users with complete data isolation, efficient querying with indexes on user_id and completed fields

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- ✅ Secure Multi-User Isolation: Implementation will ensure users can only see and modify their own tasks
- ✅ Stateless Authentication: Using JWT tokens for independent verification by frontend and backend
- ✅ Spec-Driven Development: All implementation decisions will be derived from written specifications
- ✅ Consistency Across Stack: Authentication behavior will be identical in development and production
- ✅ Developer Experience: Clear separation of concerns between frontend and backend
- ✅ Strict User Ownership and Data Isolation: Every task belongs exclusively to one user; no cross-user access
- ✅ RESTful Consistency: Following standard HTTP methods and resource-oriented URLs with user_id in path
- ✅ Persistent and Relational Integrity: Using SQLModel ORM with proper foreign key relationships
- ✅ Authentication Library Standard: Using Better Auth for frontend authentication
- ✅ Token Format Standard: Using JWT with user_id and email in payload
- ✅ Token Transmission Standard: Using Authorization: Bearer <token> header
- ✅ Token Verification Standard: Using same BETTER_AUTH_SECRET on both sides
- ✅ User Matching Standard: Extracting user_id from JWT and enforcing against path parameters
- ✅ Error Handling Standard: Returning 401, 403, 404 for authentication/authorization issues
- ✅ Environment Configuration Standard: Using BETTER_AUTH_SECRET environment variable
- ✅ API Endpoint Standard: Using /api/{user_id}/tasks with standard HTTP methods
- ✅ Request Validation Standard: Validating title (1-200 chars) and description (≤1000 chars)
- ✅ Ownership Enforcement Standard: Verifying task.user_id == authenticated user_id on every operation
- ✅ Database Schema Standard: Tasks table with id, user_id, title, description, completed, timestamps
- ✅ Indexing Standard: Indexes on tasks.user_id and tasks.completed
- ✅ Frontend Pattern Standard: Using Tailwind CSS, server components, client components for interactivity
- ✅ No Session-Based Authentication: Using stateless JWT only
- ✅ No Direct Database Access from Frontend: All data accessed through FastAPI
- ✅ No Additional Fields in Tasks Table: Sticking to required fields only
- ✅ No Pagination or Filtering: Deferred to future spec
- ✅ No Bulk Operations: Only individual task operations

## Project Structure

### Documentation (this feature)

```text
specs/002-task-crud-ops/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (/sp.plan command)
├── data-model.md        # Phase 1 output (/sp.plan command)
├── quickstart.md        # Phase 1 output (/sp.plan command)
├── contracts/           # Phase 1 output (/sp.plan command)
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)

```text
backend/
├── src/
│   ├── models/
│   │   ├── task.py      # Task model with SQLModel and user relationship
│   │   └── user.py      # User model (managed by Better Auth)
│   ├── services/
│   │   └── task_service.py # Task business logic
│   ├── api/
│   │   ├── auth.py      # Authentication endpoints (from Spec 1)
│   │   └── tasks.py     # Task endpoints with JWT verification and ownership enforcement
│   ├── dependencies/
│   │   └── auth.py      # JWT verification dependency (from Spec 1)
│   └── main.py          # FastAPI app entry point
└── tests/
    ├── unit/
    ├── integration/
    └── contract/

frontend/
├── src/
│   ├── components/
│   │   ├── TaskList.tsx # Component to display list of tasks
│   │   ├── TaskForm.tsx # Component for creating/updating tasks
│   │   └── TaskItem.tsx # Component for individual task display/edit
│   ├── pages/
│   ├── lib/
│   │   └── api.ts       # API client with JWT token attachment (extended from Spec 1)
│   └── contexts/
│       └── auth.tsx     # Authentication context (from Spec 1)
├── app/
│   ├── tasks/
│   │   ├── page.tsx     # Main tasks page (server component)
│   │   └── [id]/
│   │       └── page.tsx # Individual task page (server component)
│   └── globals.css      # Global styles with Tailwind directives
└── tests/
    ├── unit/
    └── integration/

specs/
└── 002-task-crud-ops/ # This feature's specifications
```

**Structure Decision**: Web application with separate frontend (Next.js) and backend (FastAPI) following the monorepo structure. The frontend handles task management UI with responsive Tailwind CSS components, while the backend provides secure API endpoints that enforce user ownership through JWT verification and SQLModel database operations.

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| [N/A] | [No violations identified] | [All constitutional principles followed] |
