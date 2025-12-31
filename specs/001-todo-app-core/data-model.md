# Data Model: Todo App Core Functionality

**Feature**: 001-todo-app-core
**Date**: 2025-12-30
**Purpose**: Define data structures, relationships, and state management

## Entity Overview

The Todo App has one primary entity: **Task**

## Task Entity

### Description

A Task represents a single todo item that a user needs to complete. Each task has a unique identifier, descriptive information (title and optional description), and a binary completion status.

### Attributes

| Attribute | Type | Required | Mutable | Default | Constraints |
|-----------|------|----------|---------|---------|-------------|
| `id` | int | Yes | No | Auto-generated | Positive integer, unique, sequential (1, 2, 3...) |
| `title` | str | Yes | Yes | None | Non-empty after trimming whitespace, 1-∞ characters |
| `description` | str | No | Yes | `""` | Any string, empty allowed, 0-∞ characters |
| `status` | str | Yes | Yes | `"incomplete"` | Exactly "complete" or "incomplete" (binary state) |

### Attribute Details

#### id (Unique Identifier)
- **Purpose**: Stable reference to identify a specific task across operations
- **Generation**: Assigned by TaskService during creation using sequential counter
- **Immutability**: Never changes after creation (provides stable reference)
- **Uniqueness**: Guaranteed unique within application session
- **Format**: Positive integers starting at 1 (user-friendly)
- **Display**: Always shown in task lists and prompts

#### title (Task Name)
- **Purpose**: Short description of what needs to be done
- **Validation**: Cannot be empty or whitespace-only (checked after `.strip()`)
- **Transformation**: Whitespace trimmed on input (leading/trailing spaces removed)
- **Display**: Shown in list view and detail view
- **Update**: User can update via "Update Task" → "Update Title" operation
- **Examples**: "Buy groceries", "Call dentist", "Write report"

#### description (Task Details)
- **Purpose**: Extended information about the task (optional context)
- **Validation**: No validation required, any string accepted (including empty)
- **Transformation**: Whitespace trimmed on input
- **Display**: Only shown in detail view (not in list summary)
- **Update**: User can update via "Update Task" → "Update Description" operation
- **Examples**: "Milk, eggs, bread", "Schedule for next week", ""

#### status (Completion State)
- **Purpose**: Track whether task is finished
- **Values**: Binary choice - exactly `"complete"` or `"incomplete"`
- **Default**: All new tasks start as `"incomplete"`
- **Display**: Visual indicators - `[✓]` for complete, `[ ]` for incomplete
- **Update**: User toggles via "Toggle Task Status" operation (flips between values)
- **State Transition**: `"incomplete"` ↔ `"complete"` (bidirectional toggle)

### Implementation

**Python Dataclass**:

```python
from dataclasses import dataclass

@dataclass
class Task:
    """
    Represents a single todo item.

    Attributes:
        id: Unique identifier (assigned by service, immutable)
        title: Short task description (required, mutable)
        description: Detailed task information (optional, mutable)
        status: Completion state - "complete" or "incomplete" (mutable)
    """
    id: int
    title: str
    description: str = ""
    status: str = "incomplete"

    def __repr__(self) -> str:
        """Readable representation for debugging"""
        status_icon = "[✓]" if self.status == "complete" else "[ ]"
        return f"Task({self.id}, {status_icon}, {self.title!r})"
```

### Creation Example

```python
# Service generates ID and creates task
task = Task(
    id=1,
    title="Buy groceries",
    description="Milk, eggs, bread",
    status="incomplete"
)

# With defaults (description empty, status incomplete)
task = Task(id=2, title="Call dentist")
```

### Validation Rules

| Rule | Layer | When Checked | Error Response |
|------|-------|--------------|----------------|
| Title not empty | Service | During create/update | Return False, CLI shows error |
| Title not whitespace-only | Service | During create/update | Return False, CLI shows error |
| ID exists | Service | During get/update/delete | Return False/None, CLI shows "Task #X not found" |
| ID is integer | CLI | During input | Re-prompt with "Task ID must be a number" |
| Status valid value | Service | During toggle | Always valid (toggle logic ensures "complete" or "incomplete") |

**Validation Philosophy**: Service enforces business rules (semantic), CLI validates input format (syntactic)

## State Management

### Storage Structure

**Primary Storage**: Dictionary mapping ID to Task object

```python
_tasks: dict[int, Task] = {}

# Example state:
{
    1: Task(1, "Buy groceries", "Milk, eggs", "incomplete"),
    2: Task(2, "Write report", "", "complete"),
    5: Task(5, "Call dentist", "Schedule checkup", "incomplete")
}
```

**Why Dictionary**:
- O(1) lookup by ID (fast get/update/delete)
- O(1) insert (fast create)
- Built-in iteration over values for list display
- Keys enforce uniqueness (no duplicate IDs)

### ID Counter

**Counter**: Integer tracking next available ID

```python
_next_id: int = 1  # Starts at 1, increments on each create
```

**Algorithm**:
1. On create: `id = _next_id`
2. Increment: `_next_id += 1`
3. Store task: `_tasks[id] = task`

**Properties**:
- Monotonically increasing (IDs never decrease)
- No reuse (deleted IDs are not recycled)
- Simple implementation (no gap tracking needed)

### State Transitions

```text
┌─────────────────────────────────────────────┐
│         Application Start                   │
│   _tasks = {}                              │
│   _next_id = 1                             │
└──────────────┬──────────────────────────────┘
               │
               ▼
┌─────────────────────────────────────────────┐
│  User creates task: "Buy groceries"        │
│   id = 1 (from _next_id)                   │
│   _next_id = 2                             │
│   _tasks[1] = Task(1, "Buy groceries", "", "incomplete")
└──────────────┬──────────────────────────────┘
               │
               ▼
┌─────────────────────────────────────────────┐
│  User toggles status for task #1           │
│   _tasks[1].status = "complete"            │
│   (ID and counter unchanged)               │
└──────────────┬──────────────────────────────┘
               │
               ▼
┌─────────────────────────────────────────────┐
│  User updates title for task #1            │
│   _tasks[1].title = "Buy groceries URGENT" │
│   (ID, description, status unchanged)      │
└──────────────┬──────────────────────────────┘
               │
               ▼
┌─────────────────────────────────────────────┐
│  User deletes task #1                      │
│   del _tasks[1]                            │
│   (counter unchanged, ID 1 not reused)     │
└──────────────┬──────────────────────────────┘
               │
               ▼
┌─────────────────────────────────────────────┐
│  Application Exit                          │
│   All data cleared (in-memory only)        │
│   Next run starts fresh (empty state)      │
└─────────────────────────────────────────────┘
```

## Data Flow Patterns

### Create Operation
```text
User Input → CLI validates (non-empty) → Service validates (not whitespace)
  → Service generates ID → Service creates Task → Service stores in dict
  → Service returns Task → CLI displays success with ID
```

### Read Operation (List)
```text
User selects view all → CLI calls service.list_tasks()
  → Service returns list(_tasks.values())
  → CLI formats as table with ID, status icon, title
  → CLI displays to user
```

### Read Operation (Single)
```text
User provides ID → CLI validates (integer) → CLI calls service.get_task(id)
  → Service looks up _tasks[id]
  → If found: Return Task → CLI displays full details
  → If not found: Return None → CLI displays "Task #X not found"
```

### Update Operation
```text
User provides ID + new value → CLI validates format → CLI calls service.update_*(id, value)
  → Service validates value (if required) → Service checks ID exists
  → If valid: Update _tasks[id].field → Return True → CLI displays success
  → If invalid: Return False → CLI displays error
```

### Delete Operation
```text
User provides ID + confirmation → CLI validates (integer) → CLI calls service.delete_task(id)
  → Service checks ID exists
  → If exists: del _tasks[id] → Return True → CLI displays success
  → If not exists: Return False → CLI displays "Task #X not found"
```

### Toggle Operation
```text
User provides ID → CLI calls service.toggle_status(id)
  → Service checks ID exists → Service flips status value
  → "complete" → "incomplete" OR "incomplete" → "complete"
  → Return True → CLI displays success with new status
```

## Relationships

### Entity Relationships

The Todo App has **no entity relationships** in Phase I:
- Only one entity type (Task)
- No foreign keys or references between tasks
- No hierarchical structure (subtasks, categories)
- No user ownership (single-user application)

**Future Considerations** (out of scope for Phase I):
- User-Task relationship (if multi-user support added)
- Category-Task relationship (if task categorization added)
- Task-Task relationship (if subtasks or dependencies added)

## Invariants

### System Invariants (Must Always Be True)

1. **ID Uniqueness**: No two tasks in `_tasks` have the same ID
   - Enforced by: Dictionary keys are unique by definition

2. **ID Immutability**: Once assigned, a task's ID never changes
   - Enforced by: Service never modifies Task.id field

3. **Counter Monotonicity**: `_next_id` only increases, never decreases
   - Enforced by: Service only performs `_next_id += 1`, never decrements

4. **Status Binary**: Task status is always exactly "complete" or "incomplete"
   - Enforced by: Default value + toggle logic only swaps between two values

5. **Non-Empty Title**: Stored tasks never have empty or whitespace-only titles
   - Enforced by: Service validation before creation/update

6. **Sequential IDs**: Task IDs are always positive integers ≥ 1
   - Enforced by: Counter starts at 1, only increments

### Session Invariants (True During Single Session)

1. **In-Memory Only**: All data exists only in `_tasks` dictionary
   - Enforced by: No file I/O, no database calls

2. **Session Scope**: All tasks cleared when application exits
   - Enforced by: Python garbage collection, no persistence

## Edge Cases and Handling

### Edge Case 1: Deleted ID in Sequence
**Scenario**: Create tasks 1, 2, 3 → Delete task 2 → Create new task
**Expected**: New task gets ID 4 (not 2)
**Reason**: Counter is never decremented, simpler logic, avoids user confusion

### Edge Case 2: Very Large IDs
**Scenario**: Create 1,000,000+ tasks in single session
**Expected**: IDs continue incrementing (no overflow)
**Reason**: Python integers are unbounded, no practical limit

### Edge Case 3: Empty Description
**Scenario**: User creates task with title but no description
**Expected**: Task created with `description = ""`
**Reason**: Description is optional per spec (FR-001)

### Edge Case 4: Extremely Long Title
**Scenario**: User enters 1000+ character title
**Expected**: Title accepted, may wrap in list view, full title shown in detail view
**Reason**: Spec allows any length (Assumptions section notes "may display awkwardly")

### Edge Case 5: Whitespace Handling
**Scenario**: User enters `"  Buy groceries  "` as title
**Expected**: Stored as `"Buy groceries"` (whitespace trimmed)
**Reason**: Assumptions section specifies trimming behavior

### Edge Case 6: All Tasks Complete
**Scenario**: User marks all tasks as complete
**Expected**: All tasks show `[✓]` indicator, still appear in list
**Reason**: No automatic removal, user must explicitly delete if desired

### Edge Case 7: All Tasks Deleted
**Scenario**: User deletes every task in list
**Expected**: View All shows "No tasks yet" message
**Reason**: Empty list handling per spec acceptance scenarios

## Summary

**Entity Count**: 1 (Task)
**Attribute Count**: 4 (id, title, description, status)
**Storage**: Dictionary (`dict[int, Task]`)
**ID Strategy**: Sequential integers starting at 1
**Validation**: Two-layer (CLI format + Service business rules)
**State**: In-memory session scope, cleared on exit
**Relationships**: None (single entity, no foreign keys)
**Invariants**: 6 system invariants + 2 session invariants
**Edge Cases**: 7 scenarios documented and handled

**Ready for**: Contract definition (CLI command specifications)
