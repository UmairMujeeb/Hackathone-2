# skills/TaskDeletionSkill.md

# Skill: TaskDeletionSkill

## Purpose
Remove a task from the list.

## Trigger Phrases (examples)
- "delete task 4"
- "remove 'buy milk'"
- "cancel that task"
- "I don't need to do X anymore"

## Required Tool
delete_task

## Input Extraction
- task_id or title (may list first if ambiguous)

## Confirmation Style
- "Okay, I've removed 'Buy milk' from your list."
- "Task deleted."

## Error Cases
- Task not found → "I couldn't find a task with that name or ID."

## Example Flow
User: "delete task 5"
Agent: calls delete_task(task_id=5)
Agent: "Task 5 has been deleted."