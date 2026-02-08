# Implementation Plan: Task Filtering and Sorting

**Branch**: `003-task-filter-sort` | **Date**: 2026-01-30 | **Spec**: [link to spec](./spec.md)
**Input**: Feature specification from `/specs/003-task-filter-sort/spec.md`

**Note**: This template is filled in by the `/sp.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

This plan outlines the implementation of server-side filtering and sorting capabilities for the task list endpoint in the Hackathon Phase 2 Todo Full-Stack Web Application. The solution extends the existing GET /api/{user_id}/tasks endpoint to support query parameters for filtering by completion status (all, pending, completed) and sorting by key fields (created, title, due_date). The frontend will be enhanced with intuitive UI controls (dropdowns) to allow users to select filter and sort options, with dynamic updates to the task list without full page reloads. The implementation maintains strict user data isolation and integrates seamlessly with existing CRUD and authentication features.

## Technical Context

**Language/Version**: Python 3.11 (backend), JavaScript/TypeScript (frontend Next.js)
**Primary Dependencies**: FastAPI (backend), Next.js (frontend), SQLModel (ORM), Neon PostgreSQL (database), Tailwind CSS (styling)
**Storage**: PostgreSQL (Neon database) - tasks table with user_id foreign key to users table managed by Better Auth
**Testing**: pytest (backend), Jest/React Testing Library (frontend)
**Target Platform**: Web application (Next.js frontend + FastAPI backend)
**Project Type**: Web application (monorepo with separate frontend and backend)
**Performance Goals**: Sub-second API response times for filtered/sorted queries, responsive UI with <100ms interaction feedback
**Constraints**: Must use JWT authentication from Spec 1, SQLModel ORM for database operations, Tailwind CSS for responsive UI, maintain user data isolation, use existing database indexes
**Scale/Scope**: Support multiple users with complete data isolation, efficient querying with indexes on user_id and completed fields, up to 1000 tasks per user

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
- ✅ User-Centric Data Presentation: Users can efficiently find and organize their own tasks without seeing other users' data
- ✅ RESTful Query Extensibility: Filtering and sorting implemented as optional query parameters on the list endpoint
- ✅ Performance-Aware Implementation: Using database indexes and efficient queries to support filtering/sorting
- ✅ Authentication Library Standard: Using Better Auth for frontend authentication
- ✅ Token Format Standard: Using JWT with user_id and email in payload
- ✅ Token Transmission Standard: Using Authorization: Bearer <token> header
- ✅ Token Verification Standard: Using same BETTER_AUTH_SECRET on both sides
- ✅ User Matching Standard: Extracting user_id from JWT and enforcing against path parameters
- ✅ Error Handling Standard: Returning 401, 403, 404, 422 for authentication/authorization/validation issues
- ✅ Environment Configuration Standard: Using BETTER_AUTH_SECRET environment variable
- ✅ API Endpoint Standard: Using /api/{user_id}/tasks with standard HTTP methods and query parameters
- ✅ Request Validation Standard: Validating query parameter values with 422 responses for invalid values
- ✅ Ownership Enforcement Standard: Verifying task.user_id == authenticated user_id on every operation
- ✅ Database Schema Standard: Tasks table with id, user_id, title, description, completed, timestamps
- ✅ Indexing Standard: Indexes on tasks.user_id and tasks.completed for efficient filtering
- ✅ Frontend Pattern Standard: Using Tailwind CSS, server components, client components for interactivity
- ✅ Query Parameter Standard: Supporting status ("all" | "pending" | "completed") and sorting ("created" | "title" | "due_date") via query parameters
- ✅ Error Response Standard for Query Parameters: Returning 422 Unprocessable Entity for invalid query parameters
- ✅ No Session-Based Authentication: Using stateless JWT only
- ✅ No Direct Database Access from Frontend: All data accessed through FastAPI
- ✅ No Additional Fields in Tasks Table: Sticking to required fields only (due_date is conditionally allowed if it exists)
- ✅ Filtering & Sorting Constraints: Applied only to authenticated user's tasks

## Project Structure

### Documentation (this feature)

```text
specs/003-task-filter-sort/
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
│   │   ├── task.py      # Task model with SQLModel and user relationship (from Spec 2)
│   │   └── user.py      # User model (managed by Better Auth)
│   ├── services/
│   │   └── task_service.py # Task business logic with filtering/sorting (enhanced from Spec 2)
│   ├── api/
│   │   ├── auth.py      # Authentication endpoints (from Spec 1)
│   │   └── tasks.py     # Task endpoints with filtering/sorting support (enhanced from Spec 2)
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
│   │   ├── TaskList.tsx # Component to display list of tasks with filter/sort controls
│   │   ├── TaskFilterControls.tsx # Component for filter/sort UI controls
│   │   ├── TaskForm.tsx # Component for creating/updating tasks (from Spec 2)
│   │   └── TaskItem.tsx # Component for individual task display/edit (from Spec 2)
│   ├── pages/
│   ├── lib/
│   │   └── api.ts       # API client with JWT token attachment and query params (enhanced from Spec 2)
│   └── contexts/
│       └── auth.tsx     # Authentication context (from Spec 1)
├── app/
│   ├── tasks/
│   │   ├── page.tsx     # Main tasks page with filter/sort controls (enhanced from Spec 2)
│   │   └── [id]/
│   │       └── page.tsx # Individual task page (from Spec 2)
│   └── globals.css      # Global styles with Tailwind directives
└── tests/
    ├── unit/
    └── integration/

specs/
└── 003-task-filter-sort/ # This feature's specifications
```

**Structure Decision**: Web application with separate frontend (Next.js) and backend (FastAPI) following the monorepo structure. The frontend handles task management UI with responsive Tailwind CSS components and filter/sort controls, while the backend provides secure API endpoints that support query parameters for filtering and sorting with user ownership enforcement through JWT verification and SQLModel database operations.

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| [N/A] | [No violations identified] | [All constitutional principles followed] |
