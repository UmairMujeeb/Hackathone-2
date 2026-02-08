---
id: "11"
title: "constitution-update-task-filtering"
stage: "constitution"
date_iso: "2026-01-20"
surface: "agent"
model: "Qwen"
feature: "task-filtering"
branch: "main"
user: "user"
command: "/sp.constitution"
labels: ["constitution", "task-management", "filtering", "sorting"]
spec: "null"
ticket: "null"
adr: "null"
pr: "null"
files_yaml:
  - ".specify/memory/constitution.md"
tests_yaml: []
links:
  spec: "null"
  ticket: null
  adr: null
  pr: null
---

# Constitution Update for Task Filtering and Sorting

## Original Prompt

Project: Hackathon Phase 2 – Todo Full-Stack Web Application (Task Filtering and Sorting Spec)

Core principles:
- User-centric data presentation: Users should be able to efficiently find and organize their own tasks without seeing any data from other users
- RESTful query extensibility: Filtering and sorting implemented as optional query parameters on the list endpoint, preserving clean API design
- Performance-aware: Use database indexes and efficient queries to support filtering/sorting even with growing task counts
- Seamless integration: Build directly on top of Spec 1 (JWT authentication + user isolation) and Spec 2 (basic CRUD + ownership enforcement)
- Spec-driven consistency: All enhancements must be described in written specifications before implementation; no undocumented features

Key standards:
- Primary endpoint affected: GET /api/{user_id}/tasks
- Supported query parameters:
  - status: "all" | "pending" | "completed" (default: "all")
  - sort: "created" | "title" | "due_date" (default: "created", descending for dates, ascending for title)
- Backend filtering: Apply status filter via tasks.completed == False (pending) / True (completed); combine with user_id ownership
- Backend sorting: Use SQL ORDER BY clause; support ascending/descending (add direction param if needed later)
- Frontend support: Add UI controls (dropdown/select for status, sort options) in task list page; update API calls to include query params
- Response: Same task object shape as basic list, but filtered/sorted; include total count or metadata if simple (optional)
- Database optimizations: Ensure indexes on tasks.user_id, tasks.completed, tasks.created_at, tasks.title
- Error handling: Invalid query params → 422 Unprocessable Entity with detail message
- Spec location: Canonical definition in @specs/features/task-filtering.md (or similar); cross-reference @specs/api/rest-endpoints.md (update list endpoint description), @specs/database/schema.md (index notes)
- Alignment: Update @specs/api/rest-endpoints.md to document new query params and their behavior

Constraints:
- Filtering & sorting only apply to the authenticated user's tasks (enforced via JWT from Spec 1)
- No additional status types beyond pending/completed (e

## Response Summary

Updated the project constitution to include new principles for the Task Filtering and Sorting Spec. The updated constitution now includes:

- New core principles for user-centric data presentation, RESTful query extensibility, and performance-aware implementation
- Additional standards for query parameters, response metadata, and error handling
- Development constraints to ensure filtering and sorting only apply to authenticated user's tasks
- Development workflow requirements for task filtering and sorting implementation

The constitution version has been incremented from 1.1.0 to 1.2.0 to reflect the addition of new principles and standards for the Task Filtering and Sorting feature.

## Outcome

The project constitution has been successfully updated with all the specified principles and standards for the Hackathon Phase 2 Task Filtering and Sorting feature. The document now serves as the governing framework for all development activities related to this project, ensuring consistent implementation of filtering and sorting capabilities while maintaining security and performance standards.