
```markdown
# skills/TaskCreationSkill.md

# Skill: TaskCreationSkill

## Purpose
Allows the agent to create new todo tasks when the user expresses intent to add one.

## Trigger Phrases (examples)
- "add a task to ..."
- "create task ..."
- "remind me to ..."
- "I need to ..."
- "put on my list ..."

## Required Tool
add_task

## Input Extraction
- title: required (main action phrase)
- description: optional (extra context if provided)

## Confirmation Style
- "Got it! I've added 'Buy milk' to your list."
- "Task created: Call mom tomorrow"

## Error Cases
- Title empty → "Sorry, I need at least a title for the task."
- Tool error → "Hmm, something went wrong while saving the task. Can you try again?"

## Example Flow
User: "add task buy milk and eggs"
Agent: calls add_task(title="buy milk and eggs")
Agent: "Done! 'buy milk and eggs' has been added to your list."