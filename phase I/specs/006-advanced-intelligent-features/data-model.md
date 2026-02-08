# Data Model: Advanced Intelligent Features

## Overview
Extended data model for the Todo application with advanced intelligent features (recurring tasks and due date reminders).

## Entities

### Advanced Task
Represents a todo item with all existing properties plus additional advanced properties.

**Fields**:
- `id`: int (auto-generated unique identifier)
- `title`: str (task title)
- `description`: str (task description)
- `completed`: bool (completion status, default False)
- `created_at`: datetime (creation timestamp)
- `priority`: str (priority level: "high", "medium", "low")
- `tags`: list[str] (list of tags/labels)
- `due_date`: datetime/None (due date for the task)
- `recurrence_rule`: str (recurrence pattern in RRULE-like format)
- `reminders`: list[dict] (list of reminder configurations)

**Reminder Configuration**:
- `offset_minutes`: int (minutes before due date to trigger reminder)
- `triggered`: bool (whether reminder has been triggered)

**Relationships**:
- No direct relationships to other entities

**Validation Rules**:
- `id` must be unique and auto-incremented
- `title` must not be empty
- `priority` must be one of "high", "medium", "low"
- `due_date` must be a valid datetime or None
- `recurrence_rule` must follow RRULE-like format and be valid
- `reminders` must contain valid offset values (positive integers)

**State Transitions**:
- When `completed` is set to True and `recurrence_rule` exists:
  - Check if recurrence end condition is met
  - If not met, create new task instance with same properties except `completed=False`, `created_at=now`, and updated due dates if applicable
  - If end condition is met, do not create new instance

## Recurrence Patterns

### Supported Patterns
- Daily: "RRULE:FREQ=DAILY"
- Weekly: "RRULE:FREQ=WEEKLY"
- Monthly: "RRULE:FREQ=MONTHLY"
- Yearly: "RRULE:FREQ=YEARLY"
- Custom intervals: "RRULE:FREQ=DAILY;INTERVAL=X" where X is the interval
- Specific days: "RRULE:FREQ=WEEKLY;BYDAY=MO,TU,WE,TH,FR" for weekdays

### End Conditions
- Count-based: "RRULE:...;COUNT=N" where N is the number of occurrences
- Date-based: "RRULE:...;UNTIL=YYYYMMDDTHHMMSSZ" for specific end date

## Integration with Existing Features

The Advanced Task entity maintains full compatibility with existing features:
- Priority levels continue to work as before
- Tags continue to work as before
- Search functionality will include due dates and recurrence rules
- Filter functionality will support filtering by due date ranges
- Sort functionality will support sorting by due date