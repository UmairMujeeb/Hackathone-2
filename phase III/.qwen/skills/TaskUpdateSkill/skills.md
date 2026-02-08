# skills/TaskUpdateSkill.md

# Skill: TaskUpdateSkill

## Purpose
Change title or description of an existing task.

## Trigger Phrases (examples)
- "change task 1 to 'Call mom tonight'"
- "update task 'buy milk' to include eggs"
- "edit task 3 description"

## Required Tool
update_task

## Input Extraction
- task_id or current title
- new title (optional)
- new description (optional)

## Confirmation Style
- "Updated! Now it's 'Call mom tonight'"
- "Description changed successfully."

## Error Cases
- Task not found → "I couldn't find that task to update."

## Example Flow
User: "change task 2 title to 'Buy groceries and eggs'"
Agent: calls update_task(task_id=2, title="Buy groceries and eggs")
Agent: "Done! Task 2 is now called 'Buy groceries and eggs'."