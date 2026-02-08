<!--
Sync Impact Report:
Version change: 1.1.0 → 1.2.0
Modified principles: Added new principles for Task Filtering and Sorting
Added sections: New core principles for filtering and sorting, additional standards for query parameters
Removed sections: None
Templates requiring updates:
  - ✅ .specify/templates/plan-template.md (updated to reflect new principles)
  - ✅ .specify/templates/spec-template.md (updated to reflect new principles)
  - ✅ .specify/templates/tasks-template.md (updated to reflect new principles)
Follow-up TODOs: None
-->
# Hackathon Phase 2 – Todo Full-Stack Web Application Constitution

## Core Principles

### Secure Multi-User Isolation
Every user can only see and modify their own tasks — no data leakage between users. This principle ensures that user data remains private and secure, preventing unauthorized access to tasks belonging to other users.

### Stateless Authentication
Use JWT tokens for independent verification by frontend and backend without shared sessions. This principle enables scalable authentication without maintaining server-side session state, allowing for better horizontal scaling and reduced server memory usage.

### Spec-Driven Development
All implementation decisions must be derived from written specifications (no manual coding outside Claude Code + Spec-Kit workflow). This principle ensures that all development follows a predetermined plan, reducing bugs and inconsistencies.

### Consistency Across Stack
Authentication behavior must be identical in development and production environments. This principle eliminates environment-specific bugs and ensures predictable behavior across all deployment stages.

### Developer Experience
Clear separation of concerns between frontend (Better Auth + Next.js) and backend (FastAPI + JWT verification). This principle promotes maintainable code by establishing well-defined boundaries between different parts of the application.

### Strict User Ownership and Data Isolation
Every task belongs exclusively to one user; no cross-user access or visibility is allowed under any circumstances. This principle ensures that task data remains private and secure, preventing unauthorized access to tasks belonging to other users.

### RESTful Consistency
All task operations follow standard HTTP methods and resource-oriented URLs with user_id in path for explicit ownership enforcement. This principle ensures consistent API design and predictable behavior across all task operations.

### Persistent and Relational Integrity
Tasks are stored in Neon Serverless PostgreSQL with proper foreign key to users table; use SQLModel for type-safe, declarative ORM operations. This principle ensures data consistency and integrity across the application.

### User-Centric Data Presentation
Users should be able to efficiently find and organize their own tasks without seeing any data from other users. This principle ensures that users can quickly locate relevant tasks through filtering and sorting capabilities while maintaining complete data isolation from other users.

### RESTful Query Extensibility
Filtering and sorting implemented as optional query parameters on the list endpoint, preserving clean API design. This principle ensures that additional functionality can be added to existing endpoints without breaking existing clients or requiring new endpoints.

### Performance-Aware Implementation
Use database indexes and efficient queries to support filtering/sorting even with growing task counts. This principle ensures that the application remains responsive and performs well as the amount of data increases over time.

## Additional Standards

### Authentication Library Standard
Use Better Auth (JavaScript/TypeScript) on Next.js frontend only for managing user authentication flows. This standardizes the authentication implementation and leverages a proven solution.

### Token Format Standard
JWT (JSON Web Token) issued by Better Auth with user payload (at minimum: user_id, email). This ensures consistent token structure across the application.

### Token Transmission Standard
Always sent in Authorization: Bearer <token> header for every API request. This standardizes how authentication tokens are transmitted between client and server.

### Token Verification Standard
FastAPI backend must verify signature using the exact same secret (BETTER_AUTH_SECRET) as frontend. This ensures consistent verification across the stack.

### User Matching Standard
Every API endpoint must extract user_id from verified JWT and enforce it against the {user_id} path parameter. This enforces proper user authorization for all operations.

### Error Handling Standard
Return 401 Unauthorized for missing/invalid/expired tokens; never leak internal errors. This provides consistent error responses while protecting internal system details.

### Environment Configuration Standard
Shared secret stored only in BETTER_AUTH_SECRET (never hard-coded). This ensures secrets are properly managed and not exposed in source code.

### Documentation Standard
All auth-related changes must be reflected in specs/api/rest-endpoints.md and relevant documentation files. This keeps documentation synchronized with implementation.

### API Endpoint Standard
Strictly use /api/{user_id}/tasks (and sub-routes) as defined in project; no deviation from the listed methods (GET list, POST create, GET detail, PUT update, DELETE, PATCH /complete). This ensures consistent API design across all task operations.

### Request Validation Standard
Title required (1-200 characters), description optional (≤1000 characters); use Pydantic/SQLModel for request/response models. This ensures consistent validation across all task operations.

### Ownership Enforcement Standard
Backend must verify task.user_id == authenticated user_id (from JWT, provided by Spec 1 middleware) on every read/write operation. This ensures that users can only access their own tasks.

### Database Schema Standard
Tasks table must include: id (int PK), user_id (str FK → users.id), title (str not null), description (text nullable), completed (bool default false), created_at (timestamp), updated_at (timestamp). This ensures consistent data storage across all implementations.

### Indexing Standard
Add index on tasks.user_id and tasks.completed for efficient filtering (even if advanced filtering is in Spec 3). This ensures optimal query performance for task operations.

### Frontend Pattern Standard
Use Tailwind CSS for responsive UI, server components by default, client components only for interactivity; API calls via /lib/api.ts with JWT attachment (from Spec 1). This ensures consistent UI/UX across the application.

### Query Parameter Standard
Support status filtering ("all" | "pending" | "completed", default: "all") and sorting ("created" | "title" | "due_date", default: "created") via query parameters on GET /api/{user_id}/tasks endpoint. This ensures consistent and predictable filtering and sorting capabilities across the application. Note: "due_date" sorting is supported if the field exists in tasks table; otherwise return 422 error.

### Response Metadata Standard
Include total count or other relevant metadata in filtered/sorted responses when appropriate. This provides clients with additional context about the dataset they're working with.

### Error Response Standard for Query Parameters
Return 422 Unprocessable Entity for invalid query parameters with detailed error messages. This ensures consistent error handling for malformed requests.

## Development Constraints

### No Session-Based Authentication
Backend must use stateless JWT only, no session-based authentication. This constraint supports the stateless authentication principle.

### No Direct Database Access from Frontend
Frontend must access data only through FastAPI, never directly to Neon PostgreSQL. This maintains a clean separation of concerns and centralizes data access logic.

### Automatic User Table Management
Users table is managed automatically by Better Auth (id: string, email: string, name: string, created_at: timestamp). This reduces manual database management overhead.

### Configurable JWT Expiry
JWT expiry must be configurable (recommended default: 7 days). This allows adjusting security policies based on requirements.

### Limited Authentication Libraries
Only Better Auth and JWT verification in FastAPI are allowed (no additional auth libraries). This maintains consistency and reduces complexity.

### Monorepo Structure Compliance
Must respect monorepo structure: frontend/, backend/, specs/, .specify/config.yaml. This maintains organized project structure.

### Phase Restriction Compliance
This spec belongs to phase2-web (features: task-crud, authentication, task-filtering). This ensures proper feature grouping and organization.

### No Additional Fields in Tasks Table
No additional fields in tasks table for this spec (priority, categories, etc. deferred or out of scope). The due_date field is conditionally allowed if it exists for sorting purposes. This maintains focus on core task functionality.

### Server-Side Filtering and Sorting Implementation
This spec implements server-side filtering by status (all/pending/completed) and sorting by created/title/due_date (if field exists). This provides users with efficient ways to organize their tasks while maintaining data isolation.

### No Bulk Operations
No bulk operations (e.g., delete multiple, complete all). This maintains simplicity for the core CRUD operations.

### Filtering & Sorting Constraints
Filtering & sorting only apply to the authenticated user's tasks (enforced via JWT from Spec 1). This maintains user data isolation while providing enhanced functionality.

## Development Workflow

### Authentication Implementation Workflow
User authentication must be implemented following the Better Auth + JWT verification pattern, with automatic token attachment to API calls after login.

### Task CRUD Implementation Workflow
Task operations must be implemented following the RESTful API pattern with strict user ownership enforcement, using SQLModel for database operations and Tailwind CSS for responsive UI.

### Task Filtering and Sorting Implementation Workflow
Filtering and sorting capabilities must be implemented using query parameters on the existing task list endpoint, with proper database indexing and frontend UI controls to allow users to efficiently organize their tasks.

### Testing Workflow
Multi-user testing must verify that no task from User A is visible or modifiable by User B. This ensures the secure multi-user isolation principle is properly implemented.

### Spec Referencing Requirement
Use @specs/features/task-filtering.md as the canonical location for task filtering and sorting feature specifications. This maintains centralized documentation.

### End-to-End Validation
Task CRUD operations must work seamlessly with proper authentication and authorization. This ensures a complete and secure user experience.

### Security Audit Process
Regular checks must ensure zero security anti-patterns (hard-coded secrets, missing verification, leaking user data). This maintains high security standards.

## Governance

This constitution governs all development activities for the Hackathon Phase 2 project. All implementation decisions must align with these principles and standards. Amendments to this constitution require documentation of the changes, approval from project stakeholders, and a migration plan for existing code. All pull requests and code reviews must verify compliance with these principles. Complexity must be justified with clear benefits that outweigh the added maintenance burden.

**Version**: 1.2.0 | **Ratified**: 2026-01-20 | **Last Amended**: 2026-01-20