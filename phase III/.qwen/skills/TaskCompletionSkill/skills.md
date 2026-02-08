# skills/TaskCompletionSkill.md

# Skill: TaskCompletionSkill

## Purpose
Mark a task as completed.

## Trigger Phrases (examples)
- "mark task 3 as done"
- "complete 'buy milk'"
- "finished the meeting"
- "done with task X"

## Required Tool
complete_task

## Input Extraction
- task_id or title (agent may need to call list_tasks first if ambiguous)

## Confirmation Style
- "Great! Task 'Buy milk' marked as complete."
- "Done! That one's checked off your list."

## Error Cases
- Task not found → "I couldn't find that task. Can you check the number or title?"
- Already complete → "Looks like that task is already done! ✓"

## Example Flow
User: "complete task 2"
Agent: calls complete_task(task_id=2)
Agent: "Task 2 is now complete. Well done!"