# Research Findings: Task Filtering and Sorting

## Decision Log

### Query Parameter Style
**Decision**: Use "pending" | "completed" | "all" for status parameter
**Rationale**: Clear and matches common terminology in todo applications
**Alternatives considered**: Boolean values (completed=true/false) - rejected as less readable

### Sort Direction Handling
**Decision**: Use implicit defaults (created/due_date = descending, title = ascending)
**Rationale**: Simpler API for phase 2 implementation
**Alternatives considered**: Explicit sort direction parameter - rejected as increasing complexity

### Due Date Sort Behavior
**Decision**: Return 422 Unprocessable Entity when sort=due_date is requested but field doesn't exist
**Rationale**: Follows the error response standard for query parameters and provides clear feedback
**Implementation**: Check if due_date column exists in tasks table; if not, return 422 with message: {"detail": "due_date sorting not supported (column missing)"}
**Alternatives considered**: Ignore and log, fallback to created date - rejected as masking the feature limitation

### Frontend State Management
**Decision**: Use URL query parameters only for state management
**Rationale**: Provides shareable links and bookmarkable states
**Alternatives considered**: Local state only, hybrid approach - rejected for simplicity and deep-linking

### Default Sort
**Decision**: Use created DESC (newest first) as default
**Rationale**: Most useful for todo lists where users typically want to see recent tasks
**Alternatives considered**: Title ASC - rejected as less practical for todo apps

### Error Response
**Decision**: Use 422 Unprocessable Entity for invalid query parameters
**Rationale**: Standard HTTP status for validation errors in FastAPI
**Alternatives considered**: 400 Bad Request - rejected as 422 is more specific for validation

## Technical Research

### FastAPI Query Parameter Patterns
- Using Query from fastapi to define optional parameters with defaults
- Validation can be done with Enum for allowed values
- Response validation with Pydantic models

### SQLModel Filtering and Sorting
- Using select() with where() clauses for filtering
- Using order_by() for sorting
- Efficient queries with existing indexes

### Next.js URLSearchParams and useSearchParams
- Built-in hooks for managing query parameters in URL
- useEffect for triggering data refetch when parameters change
- Clean integration with existing Next.js patterns

### Tailwind CSS Responsive Components
- Pre-built components for dropdowns and form elements
- Responsive design patterns that work across devices
- Integration with existing Tailwind setup