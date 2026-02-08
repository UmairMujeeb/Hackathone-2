# Research: Task CRUD Operations

## Decision: Path parameter vs JWT-only for user_id
**Rationale**: Chose to keep /api/{user_id}/tasks (explicit in URL as per project spec) rather than simplifying to /api/tasks. This approach provides defense-in-depth by having both the path parameter and JWT for verification. The backend will still cross-check that the JWT user_id matches the path user_id.
**Alternatives considered**: 
- Simplified /api/tasks: Would rely solely on JWT for user identification, which is less robust
- Headers for user_id: Less RESTful and not in line with the project specification

## Decision: HTTP methods for toggle complete
**Rationale**: Chose PATCH /api/{user_id}/tasks/{id}/complete for toggling completion status. This is more semantically correct for partial updates and aligns with RESTful principles for updating specific attributes.
**Alternatives considered**: 
- PUT /api/{user_id}/tasks/{id}: Would require sending the entire task object for a simple status change
- Custom POST endpoint: Less RESTful and not following standard conventions

## Decision: Task ID type
**Rationale**: Chose integer (auto-increment PK) for task IDs. This is simpler, requires less storage, and is sufficient for a todo application. The performance benefits of integers over UUIDs are noticeable for a simple application.
**Alternatives considered**: 
- UUID: Better for distributed systems and avoiding ID prediction, but adds complexity and storage overhead for this use case

## Decision: Timestamp handling
**Rationale**: Chose to use SQLModel's automatic created_at/updated_at handling via field(default_factory=func.now()). This ensures consistency and reduces boilerplate code while leveraging the database's timestamp capabilities.
**Alternatives considered**: 
- Manual timestamp setting: Would require more code and potential inconsistency across different operations

## Decision: Validation library
**Rationale**: Chose to use SQLModel's built-in Pydantic support for validation. This provides a single source of truth for both database models and API request/response models, reducing duplication and potential inconsistencies.
**Alternatives considered**: 
- Separate FastAPI request models: Would create duplicate models and increase maintenance overhead

## Decision: Frontend state management
**Rationale**: Chose simple fetch + useState/useEffect for phase 2. This avoids adding extra dependencies and is sufficient for basic CRUD operations. For a simple todo app, the benefits of a complex state management library don't outweigh the added complexity.
**Alternatives considered**: 
- TanStack Query / SWR: Would provide better caching and background updates, but adds complexity and dependencies for phase 2

## Research Findings

### SQLModel Best Practices
- Use SQLModel as base class for models that need both Pydantic validation and SQLAlchemy ORM features
- Leverage SQLModel's automatic Pydantic model generation for request/response validation
- Use field(sa_column=Column(...)) for custom column definitions when needed

### FastAPI + SQLModel Integration
- FastAPI automatically uses Pydantic models from SQLModel for request/response validation
- Use Depends() for authentication and dependency injection
- Leverage FastAPI's automatic OpenAPI documentation generation

### Neon PostgreSQL Connection
- Use connection pooling for production applications
- Handle connection timeouts gracefully
- Use environment variables for connection strings

### Task Ownership Enforcement
- Always verify that the authenticated user matches the resource owner
- Return 403 Forbidden when ownership doesn't match rather than 404 to avoid information leakage
- Perform ownership checks at the database query level for efficiency

### Frontend API Client Extension
- Extend the existing API client from Spec 1 to include task-specific methods
- Maintain consistent error handling across all API calls
- Implement proper loading states for better user experience