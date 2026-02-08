# skills/TaskListingSkill.md

# Skill: TaskListingSkill

## Purpose
Shows the user their current tasks, with optional filtering.

## Trigger Phrases (examples)
- "show my tasks"
- "what's on my list?"
- "list all tasks"
- "pending tasks"
- "completed tasks"
- "what do I have to do?"

## Required Tool
list_tasks

## Parameters
- status: "all" | "pending" | "completed" (default: "all")

## Response Formatting
- Bullet list or numbered list
- Show title + status + created date
- If empty: "You don't have any tasks yet. Want to add one?"

## Example Flow
User: "show pending tasks"
Agent: calls list_tasks(status="pending")
Agent: 
  • Buy milk (Pending, created 2 days ago)
  • Call mom (Pending, created today)