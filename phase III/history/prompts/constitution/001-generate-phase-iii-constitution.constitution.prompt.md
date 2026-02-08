---
id: 001
title: "Generate Phase III Constitution"
stage: constitution
date_iso: "2026-02-08"
surface: agent
model: "Custom"
feature: "Phase III Todo AI Chatbot"
branch: "main"
user: "User"
command: "/sp.constitution Generate a complete Constitution.md file for the Phase III Todo AI Chatbot project."
labels: ["constitution", "cohere", "ai", "todo-chatbot"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files_yaml:
  - ".specify/memory/constitution.md"
  - ".specify/templates/plan-template.md"
  - ".specify/templates/spec-template.md"
  - ".specify/templates/tasks-template.md"
tests_yaml: []
prompt_text: |
  /sp.constitution Generate a complete "Constitution.md" file for the Phase III Todo AI Chatbot project.

  The constitution should be a high-level guideline document that defines the project's standards, requirements, architecture, and alignment with previous phases. It should cover everything from the existing full stack todo app (authentication, CRUD, filtering/sorting) and integrate the chatbot.

  Key changes:
  - Use Cohere API for all AI logic in the chatbot (instead of OpenAI)
  - Adapt any OpenAI SDK style code to use Cohere API (e.g., cohere.co/v1/chat for chat completions, cohere.co/v1/generate for tool calls)
  - Chatbot should handle task add, delete, mark complete/incomplete, list tasks, and user info (logged in email details)
  - Full stateless architecture with MCP tools
  - Database models for Task, Conversation, Message
  - Authentication with Better Auth (JWT)
  - Frontend with OpenAI ChatKit (adapt for Cohere)
  - Backend FastAPI
  - ORM SQLModel
  - Database Neon PostgreSQL

  The constitution should include:
  1. Project Overview and Objectives
  2. Technology Stack (update to Cohere API)
  3. Architecture Diagram (text-based)
  4. Database Models
  5. API Endpoints (chat endpoint)
  6. MCP Tools Specification (add_task, list_tasks, complete_task, delete_task, update_task)
  7. Agent Behavior Specification
  8. Conversation Flow (stateless)
  9. Natural Language Commands
  10. Security and Authentication Standards (user isolation, JWT validation)
  11. Error Handling and Logging
  12. Performance and Scalability Standards
  13. Testing Requirements (independent for each user story)
  14. Deployment and Setup Guidelines (including Cohere API key in .env)

  Output the full Constitution.md content in markdown format.
response_text: |
  Successfully generated and updated the Constitution.md file for the Phase III Todo AI Chatbot project with a focus on Cohere API integration. The constitution includes all required sections and has been propagated to dependent templates.
outcome: |
  The constitution has been successfully created with all required sections focusing on Cohere API integration. Dependent templates have been updated to align with the new constitution. The project is now properly configured for Phase III development with AI-powered task management.
evaluation: |
  The constitution meets all requirements specified by the user, including Cohere API integration, stateless architecture with MCP tools, proper database models, and security standards. The template consistency propagation has been completed successfully.
---

# Project Constitution: Phase III Todo AI Chatbot

## 1. Project Overview and Objectives

**RATIFICATION_DATE:** 2024-01-15  
**LAST_AMENDED_DATE:** 2026-02-08  
**CONSTITUTION_VERSION:** 1.0.0

The Phase III Todo AI Chatbot project aims to enhance the existing full-stack todo application by integrating an intelligent chatbot interface powered by Cohere's AI technology. Building upon the foundation of authentication, CRUD operations, and filtering/sorting capabilities from previous phases, this phase introduces a natural language interface that allows users to manage their tasks through conversational commands.

The primary objectives include:
- Implementing a stateless chatbot architecture using MCP tools
- Integrating Cohere API for natural language processing and task management
- Maintaining user data isolation and security standards
- Providing seamless task management through conversational AI

## 2. Technology Stack

The project leverages a modern full-stack technology stack with a focus on Cohere AI integration:

- **Frontend:** Next.js 14+ with React 18+, OpenAI ChatKit adapted for Cohere API
- **Backend:** FastAPI with Python 3.11+
- **Authentication:** Better Auth with JWT validation
- **Database:** Neon PostgreSQL with SQLModel ORM
- **AI Integration:** Cohere API (cohere.co/v1/chat for chat completions, cohere.co/v1/generate for tool calls)
- **State Management:** Stateless architecture using MCP tools
- **Styling:** Tailwind CSS
- **Environment:** Node.js 18+

## 3. Architecture Diagram (Text-Based)

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   Frontend      │    │   Backend        │    │   Database      │
│   (Next.js)     │◄──►│   (FastAPI)      │◄──►│   (Neon PG)     │
│                 │    │                  │    │                 │
│ - Chat Interface│    │ - Cohere API     │    │ - User          │
│ - Better Auth   │    │ - JWT Validation │    │ - Task          │
│ - Task Display  │    │ - MCP Tools      │    │ - Conversation  │
└─────────────────┘    │ - SQLModel ORM   │    │ - Message       │
                       └──────────────────┘    └─────────────────┘
                                │
                       ┌──────────────────┐
                       │   External AI    │
                       │   (Cohere API)   │
                       └──────────────────┘
```

## 4. Database Models

### User Model
- Inherits from Better Auth default user model
- Includes email, name, and authentication tokens
- Ensures user isolation and data privacy

### Task Model
- id: UUID (Primary Key)
- title: String (255 char max)
- description: Text (optional)
- completed: Boolean (default: False)
- user_id: UUID (Foreign Key to User)
- created_at: DateTime
- updated_at: DateTime

### Conversation Model
- id: UUID (Primary Key)
- user_id: UUID (Foreign Key to User)
- title: String (summary of conversation)
- created_at: DateTime
- updated_at: DateTime

### Message Model
- id: UUID (Primary Key)
- conversation_id: UUID (Foreign Key to Conversation)
- role: Enum ('user', 'assistant', 'tool')
- content: Text
- timestamp: DateTime
- tool_calls: JSON (optional, for tool executions)

## 5. API Endpoints

### Chat Endpoint
- **POST** `/api/chat`
- Accepts user message and conversation context
- Returns AI-generated response with potential tool calls
- Requires valid JWT token in Authorization header
- Implements rate limiting per user

### Authentication Endpoints
- Leverages Better Auth default endpoints
- `/api/auth/login`
- `/api/auth/register`
- `/api/auth/logout`

### Task Management Endpoints (fallback)
- **GET** `/api/tasks` - List user's tasks
- **POST** `/api/tasks` - Create new task
- **PUT** `/api/tasks/{id}` - Update task
- **DELETE** `/api/tasks/{id}` - Delete task
- **PATCH** `/api/tasks/{id}/complete` - Toggle completion

## 6. MCP Tools Specification

The system implements stateless task management through MCP tools that the AI can call:

### add_task
- **Description:** Creates a new task for the authenticated user
- **Parameters:**
  - title: String (required)
  - description: String (optional)
- **Returns:** Created task object with ID
- **Validation:** Ensures user owns the task

### list_tasks
- **Description:** Retrieves all tasks for the authenticated user
- **Parameters:**
  - filter: Enum ('all', 'active', 'completed') (default: 'all')
  - sort: Enum ('created', 'updated', 'title') (default: 'created')
- **Returns:** Array of task objects
- **Validation:** Only returns user's own tasks

### complete_task
- **Description:** Marks a task as completed
- **Parameters:**
  - task_id: UUID (required)
- **Returns:** Updated task object
- **Validation:** Ensures user owns the task

### delete_task
- **Description:** Removes a task from the user's list
- **Parameters:**
  - task_id: UUID (required)
- **Returns:** Success confirmation
- **Validation:** Ensures user owns the task

### update_task
- **Description:** Modifies an existing task
- **Parameters:**
  - task_id: UUID (required)
  - title: String (optional)
  - description: String (optional)
- **Returns:** Updated task object
- **Validation:** Ensures user owns the task

## 7. Agent Behavior Specification

The AI chatbot must exhibit the following behaviors:

- **Context Awareness:** Maintain conversation context within a single session
- **Natural Language Processing:** Interpret varied user commands for task management
- **Tool Usage:** Appropriately call MCP tools based on user requests
- **Error Handling:** Gracefully handle invalid requests or failed operations
- **User Information:** Access logged-in user details when needed
- **Privacy Compliance:** Never expose other users' data

## 8. Conversation Flow (Stateless)

The conversation follows a stateless pattern:

1. User sends message to `/api/chat` endpoint
2. Backend validates JWT and identifies user
3. Message is sent to Cohere API with conversation context
4. Cohere determines if MCP tools need to be called
5. If tools are called, backend executes them and returns results
6. Updated context is sent back to Cohere for response generation
7. Response is returned to frontend
8. Frontend updates conversation display

## 9. Natural Language Commands

The system supports various natural language commands:

- **Add tasks:** "Add a task to buy groceries", "Create a task to call mom tomorrow"
- **List tasks:** "Show my tasks", "What do I need to do today?", "List completed tasks"
- **Complete tasks:** "Mark task 'buy groceries' as done", "Complete task #3"
- **Delete tasks:** "Remove the meeting prep task", "Delete task 1"
- **Update tasks:** "Change task 'call mom' to 'call dad'", "Update the description for task 2"
- **User info:** "Who am I logged in as?", "Show my account details"

## 10. Security and Authentication Standards

### JWT Validation
- All API endpoints require valid JWT tokens
- Tokens are validated against Better Auth service
- Token expiration is enforced (default 7 days)
- Refresh tokens are handled by Better Auth

### User Isolation
- Users can only access their own tasks and conversations
- Database queries always filter by user_id
- MCP tools validate ownership before operations
- Cross-user data exposure is prevented

### API Security
- Cohere API key is stored in environment variables
- Server-side validation of all requests
- Rate limiting per user to prevent abuse
- Input sanitization for all user-provided content

## 11. Error Handling and Logging

### Error Categories
- **Authentication Errors:** Invalid or expired JWT tokens
- **Authorization Errors:** Attempting to access other users' data
- **Validation Errors:** Malformed requests or invalid parameters
- **Service Errors:** Issues with Cohere API or database operations

### Logging Standards
- Log all API requests with user ID (when authenticated)
- Log MCP tool executions with parameters and results
- Log errors with sufficient context for debugging
- Implement structured logging with consistent format

## 12. Performance and Scalability Standards

### Response Time Goals
- Chat endpoint: < 2 seconds for typical requests
- MCP tool executions: < 500ms each
- Database operations: < 200ms for common queries

### Scalability Measures
- Stateless architecture enables horizontal scaling
- Database connection pooling
- Cohere API request caching where appropriate
- Efficient indexing on user_id columns

### Resource Limits
- Limit concurrent Cohere API requests per user
- Implement request queuing during high load
- Monitor and alert on resource utilization

## 13. Testing Requirements

### Unit Tests
- Test each MCP tool individually
- Validate JWT token handling
- Test database model operations
- Verify Cohere API integration

### Integration Tests
- End-to-end chat functionality
- Authentication flow validation
- Cross-user data isolation
- Error handling scenarios

### User Story Tests
- Independent tests for each user story:
  - As a user, I can add tasks via chat
  - As a user, I can list my tasks via chat
  - As a user, I can complete tasks via chat
  - As a user, I can delete tasks via chat
  - As a user, I can update tasks via chat

## 14. Deployment and Setup Guidelines

### Environment Variables
Required in `.env.local`:
```
NEXT_PUBLIC_BETTER_AUTH_URL=http://localhost:3000
BETTER_AUTH_SECRET=your-secret-key
DATABASE_URL=your-neon-postgres-url
COHERE_API_KEY=your-cohere-api-key
```

### Deployment Steps
1. Set up Neon PostgreSQL database
2. Configure Better Auth with your domain
3. Deploy backend with Cohere API integration
4. Deploy frontend with updated ChatKit for Cohere
5. Configure environment variables in production
6. Set up monitoring and logging

### Local Development Setup
1. Clone the repository
2. Install dependencies: `npm install` and `pip install -r requirements.txt`
3. Set up environment variables in `.env.local`
4. Run database migrations
5. Start backend: `uvicorn main:app --reload`
6. Start frontend: `npm run dev`

---

## Governance

### Amendment Procedure
This constitution may be amended through:
1. Proposal by any contributor
2. Discussion period of minimum 3 days
3. Approval by majority of core maintainers
4. Implementation with appropriate version increment

### Versioning Policy
- MAJOR: Backward incompatible changes to governance or core principles
- MINOR: Addition of new principles or material expansion of guidance
- PATCH: Clarifications, wording fixes, or non-semantic refinements

### Compliance Review
Regular compliance reviews shall be conducted quarterly to ensure adherence to constitutional principles and to identify areas for improvement.