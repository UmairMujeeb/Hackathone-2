---
id: 2
title: evolution-of-todo-update
stage: constitution
date: 2025-01-04
surface: agent
model: Qwen
feature: none
branch: main
user: user
command: /sp.constitution
labels: ["constitution", "todo-app", "hackathon", "spec-driven"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - .specify/memory/constitution.md
 - .specify/templates/plan-template.md
 - .specify/templates/spec-template.md
 - .specify/templates/tasks-template.md
tests:
 - none
---

## Prompt

Additional You are Qwen, an AI assistant for Spec-Driven Development using Spec-Kit Plus. Your task is to generate a Markdown Constitution file for Phase I of the "Evolution of Todo" Hackathon project. The constitution must define the project's purpose, core principles, tech stack, and constraints.

Project Details:
- Phase I: Build an in-memory Python console Todo app.
- Features: Add task (title and description), List tasks with status, Update task details, Delete task by ID, Mark task as complete/incomplete.
- Constraints: Strictly Spec-Driven – no manual coding. Use Qwen to generate code from specs. Clean code principles and proper Python structure.
- Tech Stack: UV for package management, Python 3.13+, Spec-Kit Plus for specs, Qwen for code generation.
- Deliverables: GitHub repo with constitution.md, specs history folder, /src folder for Python code, README.md with setup instructions, QWEN.md with instructions for using Qwen.
- For Windows: Use WSL 2.

Structure the Constitution in Markdown:
- # Project Constitution: [Project Name]
- ## Purpose
- ## Core Principles (include no manual coding, spec refinement)
- ## Tech Stack
- ## Constraints and Guidelines
- ## Phase I Specifics (features, in-memory storage using list of dicts)

Output only the Markdown content for constitution.md. Make it concise and professional.

## Response snapshot

Updated the project constitution for the "Evolution of Todo" Hackathon project to align with the specific requirements:
- Updated Purpose section to clearly define the project
- Revised Core Principles to emphasize spec-driven development, test-first approach, clean code, no manual coding, spec refinement, and technology stack compliance
- Defined Tech Stack with specific technologies and versions
- Outlined Constraints and Guidelines for development
- Specified Phase I requirements with detailed features and in-memory storage implementation

Updated dependent templates to align with the new constitution:
- plan-template.md: Updated technology stack, constitution check, and project structure
- spec-template.md: Added clean code requirement and updated technology stack compliance
- tasks-template.md: Updated constitution compliance requirements and task definitions

## Outcome

- ✅ Impact: Updated constitution and all dependent templates
- 🧪 Tests: N/A
- 📁 Files: Updated 4 files, created 1 PHR
- 🔁 Next prompts: Build feature specifications based on the updated constitution
- 🧠 Reflection: The constitution now clearly defines the project's purpose and requirements for Phase I.

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Implement the first feature specification based on the new constitution