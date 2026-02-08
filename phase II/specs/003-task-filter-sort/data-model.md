# Data Model: Task Filtering and Sorting

## Entity: Task

### Fields
- **id** (int, PK): Unique identifier for the task
- **title** (string, 1-200 chars): Task title/name
- **description** (string, optional, max 1000 chars): Detailed description of the task
- **completed** (boolean, default false): Completion status of the task
- **user_id** (string, FK to users.id): Foreign key linking to the user who owns the task
- **created_at** (timestamp): Timestamp when the task was created
- **updated_at** (timestamp): Timestamp when the task was last updated
- **due_date** (timestamp, optional): Due date for the task (if exists)

### Relationships
- **user_id** → **users.id**: Many-to-one relationship with the users table managed by Better Auth

### Validation Rules
- Title: Required, 1-200 characters
- Description: Optional, max 1000 characters
- Completed: Boolean with default value of false
- User_id: Required, must correspond to an existing user

### Indexes
- **user_id**: Index for efficient filtering by user
- **completed**: Index for efficient filtering by completion status
- **created_at**: Index for efficient sorting by creation date
- **title**: Index for efficient sorting by title
- **due_date**: Index for efficient sorting by due date (if column exists)

## API Endpoints

### GET /api/{user_id}/tasks
- **Purpose**: Retrieve tasks for a specific user with optional filtering and sorting
- **Parameters**:
  - **status** (optional): Filter by completion status ("all", "pending", "completed"; default: "all")
  - **sort** (optional): Sort by field ("created", "title", "due_date"; default: "created")
- **Response**: Array of Task objects matching the filter and sort criteria
- **Authorization**: Requires valid JWT token matching the user_id in the path

## State Transitions

### Task Completion
- **Initial State**: completed = false
- **Transition**: User marks task as complete
- **Result**: completed = true, updated_at = current_timestamp

### Task Editing
- **Initial State**: Any task property
- **Transition**: User modifies task properties
- **Result**: Updated properties, updated_at = current_timestamp