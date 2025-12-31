# CLI Interface Contract: Todo App Core Functionality

**Feature**: 001-todo-app-core
**Date**: 2025-12-30
**Purpose**: Define command interface, input/output contracts, and user interaction flow

## Command Overview

The application provides 6 core commands plus exit, accessed via menu-driven interface:

| Menu # | Command | User Story | Input Requirements | Output Format |
|--------|---------|------------|-------------------|---------------|
| 1 | Add New Task | P1 | Title (required), Description (optional) | Success message with Task ID |
| 2 | View All Tasks | P1 | None | Formatted table of all tasks |
| 3 | View Task Details | P1 | Task ID (integer) | Full task information |
| 4 | Update Task | P3 | Task ID, Field choice, New value | Success message |
| 5 | Toggle Task Status | P2 | Task ID (integer) | Success message with new status |
| 6 | Delete Task | P4 | Task ID, Confirmation (y/n) | Success message |
| 0 | Exit | N/A | None | Goodbye message, termination |

## Main Menu Interface

### Display Format

```text
========================================
        TODO APP - MAIN MENU
========================================

1. Add New Task
2. View All Tasks
3. View Task Details
4. Update Task
5. Toggle Task Status (Complete/Incomplete)
6. Delete Task
0. Exit

Enter your choice (0-6): _
```

### Input Contract

**Type**: String (converted to integer)
**Valid Values**: "0", "1", "2", "3", "4", "5", "6"
**Validation**: CLI validates numeric and range
**Error Handling**:
- Non-numeric input → "Invalid input. Please enter a number (0-6)."
- Out of range → "Invalid choice. Please enter a number between 0 and 6."
- Empty input → Treated as invalid, re-prompt

**Output**: Navigation to selected command handler or exit

## Command 1: Add New Task

### Purpose
Create a new task with title and optional description (User Story P1)

### Input Sequence

1. **Title Prompt**:
   ```text
   Enter task title: _
   ```
   - **Type**: String
   - **Required**: Yes
   - **Validation**: Cannot be empty or whitespace-only (after trim)
   - **Transformation**: Leading/trailing whitespace trimmed
   - **Error**: "Title cannot be empty. Please provide a task title."
   - **Retry**: Re-prompt until valid title provided

2. **Description Prompt**:
   ```text
   Enter task description (optional, press Enter to skip): _
   ```
   - **Type**: String
   - **Required**: No
   - **Validation**: None (any input accepted including empty)
   - **Transformation**: Leading/trailing whitespace trimmed
   - **Empty Input**: Stored as `""`

### Service Call

```python
task = service.create_task(title, description)
```

**Service Response**: `Task` object with assigned ID

### Output Format

**Success**:
```text
✓ Task #1 created successfully!

  Title: Buy groceries
  Description: Milk, eggs, bread
  Status: Incomplete [ ]

Press Enter to return to menu...
```

**Failure (Empty Title)**:
```text
[ERROR] Add Task: Title cannot be empty
        → Please provide a task title

Press Enter to try again...
```

### Acceptance Test
1. Select option 1
2. Enter title "Buy groceries"
3. Enter description "Milk, eggs, bread"
4. Verify success message shows Task #1 created
5. Return to main menu

## Command 2: View All Tasks

### Purpose
Display all tasks in a formatted list (User Story P1)

### Input Requirements
**None** - No user input needed

### Service Call

```python
tasks = service.list_tasks()
```

**Service Response**: `list[Task]` (may be empty)

### Output Format

**With Tasks** (3 tasks example):
```text
========================================
           YOUR TASKS (3)
========================================

ID  | Status | Title
----|--------|----------------------------------
1   | [ ]    | Buy groceries
2   | [✓]    | Write report
3   | [ ]    | Call dentist

Legend: [✓] = Complete, [ ] = Incomplete

Press Enter to return to menu...
```

**Empty List**:
```text
========================================
           YOUR TASKS (0)
========================================

No tasks yet. Use option 1 to add your first task!

Press Enter to return to menu...
```

**Column Specifications**:
- **ID**: Right-aligned, minimum 4 characters
- **Status**: Centered, exactly 3 characters (`[✓]` or `[ ]`)
- **Title**: Left-aligned, up to 30 characters in list view (truncated with "..." if longer)

### Acceptance Test
1. Create 3 tasks with different titles
2. Mark one task as complete
3. Select option 2 (View All Tasks)
4. Verify all 3 tasks shown with correct IDs, status indicators, and titles

## Command 3: View Task Details

### Purpose
Display full information for a specific task (User Story P1)

### Input Sequence

1. **Task ID Prompt**:
   ```text
   Enter task ID to view: _
   ```
   - **Type**: Integer
   - **Required**: Yes
   - **Validation**: Must be numeric, must exist
   - **Error (Non-numeric)**: "Invalid input. Task ID must be a number."
   - **Error (Not found)**: "Task #99 not found. Use option 2 to see available tasks."

### Service Call

```python
task = service.get_task(task_id)
```

**Service Response**: `Task | None` (None if not found)

### Output Format

**Success**:
```text
========================================
           TASK DETAILS
========================================

ID:          5
Title:       Buy groceries
Description: Milk, eggs, bread, coffee
Status:      Incomplete [ ]

Press Enter to return to menu...
```

**Not Found**:
```text
[ERROR] Task #99 not found
        → Use option 2 to see available tasks

Press Enter to return to menu...
```

**Empty Description Display**:
```text
ID:          2
Title:       Call dentist
Description: (none)
Status:      Complete [✓]
```

### Acceptance Test
1. Create task with ID 1
2. Select option 3
3. Enter ID "1"
4. Verify all 4 attributes displayed correctly

## Command 4: Update Task

### Purpose
Modify task title or description (User Story P3)

### Input Sequence

1. **Task ID Prompt**:
   ```text
   Enter task ID to update: _
   ```
   - **Type**: Integer
   - **Required**: Yes
   - **Validation**: Must be numeric, must exist

2. **Update Type Submenu**:
   ```text
   What would you like to update?

   1. Title
   2. Description
   0. Cancel

   Enter your choice (0-2): _
   ```
   - **Valid Values**: "0" (cancel), "1" (title), "2" (description)

3a. **New Title Prompt** (if choice was 1):
   ```text
   Current title: Buy groceries
   Enter new title: _
   ```
   - **Type**: String
   - **Required**: Yes
   - **Validation**: Cannot be empty or whitespace-only
   - **Error**: "Title cannot be empty."

3b. **New Description Prompt** (if choice was 2):
   ```text
   Current description: Milk, eggs, bread
   Enter new description (empty to clear): _
   ```
   - **Type**: String
   - **Required**: No
   - **Validation**: None (empty allowed)

### Service Calls

```python
# For title update
success = service.update_title(task_id, new_title)

# For description update
success = service.update_description(task_id, new_description)
```

**Service Response**: `bool` (True if updated, False if failed)

### Output Format

**Success (Title)**:
```text
✓ Task #1 title updated successfully!

  New title: Buy groceries URGENT

Press Enter to return to menu...
```

**Success (Description)**:
```text
✓ Task #2 description updated successfully!

Press Enter to return to menu...
```

**Failure (Not Found)**:
```text
[ERROR] Task #99 not found
        → Use option 2 to see available tasks

Press Enter to return to menu...
```

### Acceptance Test
1. Create task with ID 1, title "Meeting"
2. Select option 4
3. Enter ID "1"
4. Select "1" (Update Title)
5. Enter new title "Project Meeting"
6. Verify success message
7. View task details to confirm title changed

## Command 5: Toggle Task Status

### Purpose
Switch task between complete and incomplete (User Story P2)

### Input Sequence

1. **Task ID Prompt**:
   ```text
   Enter task ID to toggle status: _
   ```
   - **Type**: Integer
   - **Required**: Yes
   - **Validation**: Must be numeric, must exist
   - **Error (Not found)**: "Task #99 not found."

### Service Call

```python
success = service.toggle_status(task_id)
```

**Service Response**: `bool` (True if toggled, False if not found)

### Output Format

**Success (Incomplete → Complete)**:
```text
✓ Task #5 marked as complete! [✓]

  Title: Buy groceries

Press Enter to return to menu...
```

**Success (Complete → Incomplete)**:
```text
✓ Task #5 marked as incomplete! [ ]

  Title: Buy groceries

Press Enter to return to menu...
```

**Failure (Not Found)**:
```text
[ERROR] Task #99 not found
        → Use option 2 to see available tasks

Press Enter to return to menu...
```

### Acceptance Test
1. Create task with ID 5 (default status: incomplete)
2. Select option 5
3. Enter ID "5"
4. Verify success message shows "marked as complete"
5. Repeat steps 2-3
6. Verify success message shows "marked as incomplete"

## Command 6: Delete Task

### Purpose
Remove task permanently from system (User Story P4)

### Input Sequence

1. **Task ID Prompt**:
   ```text
   Enter task ID to delete: _
   ```
   - **Type**: Integer
   - **Required**: Yes
   - **Validation**: Must be numeric, must exist

2. **Confirmation Prompt**:
   ```text
   Delete task #9: "Write report"? (y/n): _
   ```
   - **Valid Values**: "y", "Y", "yes", "n", "N", "no" (case-insensitive)
   - **Cancel**: Any value other than yes variants cancels operation
   - **Error**: "Deletion cancelled." (if not confirmed)

### Service Call

```python
success = service.delete_task(task_id)
```

**Service Response**: `bool` (True if deleted, False if not found)

**Note**: Service call only made if user confirms

### Output Format

**Success**:
```text
✓ Task #9 "Write report" deleted successfully!

Press Enter to return to menu...
```

**Cancelled by User**:
```text
Deletion cancelled.

Press Enter to return to menu...
```

**Failure (Not Found)**:
```text
[ERROR] Task #99 not found
        → Use option 2 to see available tasks

Press Enter to return to menu...
```

**Already Deleted**:
```text
[ERROR] Task #9 not found (may have been already deleted)

Press Enter to return to menu...
```

### Acceptance Test
1. Create task with ID 9
2. Select option 6
3. Enter ID "9"
4. Enter "y" to confirm
5. Verify success message
6. Select option 2 (View All)
7. Verify task #9 no longer in list

## Command 0: Exit

### Purpose
Gracefully terminate the application

### Input Requirements
**Selection**: User selects "0" from main menu

### Process
1. Display goodbye message
2. Terminate program cleanly
3. All in-memory data cleared (automatic)

### Output Format

```text
========================================
        THANK YOU FOR USING TODO APP
========================================

All tasks cleared (in-memory session).
Your session has ended.

Goodbye!
```

**Exit Code**: 0 (successful termination)

### Acceptance Test
1. Select option 0
2. Verify goodbye message appears
3. Verify application terminates
4. Restart application
5. Verify task list is empty (data not persisted)

## Error Handling Patterns

### Input Validation Errors

**Pattern**: Clear error message + return to menu or re-prompt

```text
[ERROR] {Context}: {Problem}
        → {Suggested Action}

Press Enter to {action}...
```

**Examples**:
- `[ERROR] Invalid Input: Expected a number → Please enter a number between 0 and 6`
- `[ERROR] Task Not Found: Task #99 does not exist → Use option 2 to see available tasks`
- `[ERROR] Add Task: Title cannot be empty → Please provide a task title`

### System Errors

**Pattern**: Graceful handling with user-friendly message

**KeyboardInterrupt (Ctrl+C)**:
```text

Interrupted by user. Exiting gracefully...

Goodbye!
```

**Unexpected Exception**:
```text
[ERROR] Unexpected error occurred: {error_message}

The application will exit now. Please report this issue.
```

### Success Messages

**Pattern**: Checkmark + confirmation + key details

```text
✓ {Action} successful!

  {Relevant details}

Press Enter to return to menu...
```

## Input/Output Examples

### Full Session Example

```text
========================================
        TODO APP - MAIN MENU
========================================

1. Add New Task
2. View All Tasks
3. View Task Details
4. Update Task
5. Toggle Task Status (Complete/Incomplete)
6. Delete Task
0. Exit

Enter your choice (0-6): 1

Enter task title: Buy groceries
Enter task description (optional, press Enter to skip): Milk, eggs, bread

✓ Task #1 created successfully!

  Title: Buy groceries
  Description: Milk, eggs, bread
  Status: Incomplete [ ]

Press Enter to return to menu...

[User presses Enter]

========================================
        TODO APP - MAIN MENU
========================================

1. Add New Task
2. View All Tasks
3. View Task Details
4. Update Task
5. Toggle Task Status (Complete/Incomplete)
6. Delete Task
0. Exit

Enter your choice (0-6): 2

========================================
           YOUR TASKS (1)
========================================

ID  | Status | Title
----|--------|----------------------------------
1   | [ ]    | Buy groceries

Legend: [✓] = Complete, [ ] = Incomplete

Press Enter to return to menu...

[User presses Enter]

[Main menu displays again...]

Enter your choice (0-6): 5

Enter task ID to toggle status: 1

✓ Task #1 marked as complete! [✓]

  Title: Buy groceries

Press Enter to return to menu...

[User presses Enter]

[Main menu displays again...]

Enter your choice (0-6): 0

========================================
        THANK YOU FOR USING TODO APP
========================================

All tasks cleared (in-memory session).
Your session has ended.

Goodbye!
```

## Contract Validation

### Required Behaviors (Per Spec)

- ✅ Menu-driven interface with numeric choices (FR-014)
- ✅ Clear error messages on failures (FR-012)
- ✅ Title validation (cannot be empty) (FR-013)
- ✅ All operations require valid task ID except create (FR-011)
- ✅ Status indicators visible in output (SC-004)
- ✅ Graceful exit command provided (FR-015)
- ✅ <1 second response time (NFR-002)
- ✅ Clear, well-formatted console output (NFR-006)

### Testing Contracts

Each command must:
1. Accept specified input format
2. Validate input per contract
3. Call appropriate service method
4. Handle service response (success/failure)
5. Display output per format specification
6. Return to main menu after completion

**Ready for**: Task generation (convert plan into implementation tasks)
