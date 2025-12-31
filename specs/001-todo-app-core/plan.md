# Implementation Plan: Todo App Core Functionality

**Branch**: `001-todo-app-core` | **Date**: 2025-12-30 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/001-todo-app-core/spec.md`

## Summary

Build a console-based Todo application with full CRUD operations for task management. The application will run entirely in-memory using Python 3.13+ with a menu-driven CLI. Core operations include creating tasks (title + optional description), viewing task lists, updating task information, toggling completion status, and deleting tasks. All tasks have unique sequential IDs and binary status (complete/incomplete). The architecture follows clean separation of concerns: models for data, services for business logic, and CLI for user interaction.

## Technical Context

**Language/Version**: Python 3.13 or higher (required by constitution)
**Primary Dependencies**: Python standard library only (no external packages)
**Storage**: In-memory data structures (dictionaries for ID lookups, lists for ordered storage)
**Testing**: Manual console testing against acceptance criteria (automated tests optional for Phase I)
**Target Platform**: Any OS with Python 3.13+ (Linux, macOS, Windows via WSL)
**Project Type**: Single project with src/ structure
**Performance Goals**: <1 second response time for all operations (per NFR-002)
**Constraints**: No file I/O, no databases, no persistence, console-only interface
**Scale/Scope**: Single-user application, in-memory session state, ~200 LOC total

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

### Principle I: Console-First Architecture ✅
- **Requirement**: Console-based application only, no GUI/web/API
- **Compliance**: Spec mandates menu-driven CLI (FR-014), console output (NFR-006)
- **Status**: PASS - All user interaction via text-based console interface

### Principle II: In-Memory Storage ✅
- **Requirement**: Python data structures only, no persistence
- **Compliance**: Spec explicitly requires in-memory storage (FR-016), data clears on exit (FR-017)
- **Status**: PASS - Dictionary for Task storage, no file I/O or databases

### Principle III: Clean Code Standards ✅
- **Requirement**: Single responsibility, organized modules (models/services/UI)
- **Compliance**: NFR-004 mandates module organization, three-layer architecture planned
- **Status**: PASS - Task model, TaskService for logic, CLI module for interface

### Principle IV: Test-Driven Development ✅
- **Requirement**: Features testable via console interaction
- **Compliance**: Each user story has "Independent Test" section with console test steps
- **Status**: PASS - All 4 user stories provide concrete console test procedures

### Principle V: Pythonic Best Practices ✅
- **Requirement**: Python 3.13+, PEP 8, type hints, standard library first
- **Compliance**: NFR-001 requires Python 3.13+, NFR-003 mandates PEP 8, NFR-007 standard library only
- **Status**: PASS - Type hints planned, no external dependencies, PEP 8 formatting

### Principle VI: Spec-Driven Workflow ✅
- **Requirement**: No code without specs, follow spec → plan → tasks → implement
- **Compliance**: This plan derives directly from validated spec.md
- **Status**: PASS - Spec approved and validated before planning began

**Constitution Compliance**: ALL GATES PASSED ✅

## Project Structure

### Documentation (this feature)

```text
specs/001-todo-app-core/
├── spec.md              # Feature specification (completed)
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (Python 3.13 patterns)
├── data-model.md        # Phase 1 output (Task entity design)
├── quickstart.md        # Phase 1 output (how to run the app)
├── contracts/           # Phase 1 output (CLI commands specification)
│   └── cli-interface.md # Menu commands and input/output contracts
└── checklists/
    └── requirements.md  # Spec validation checklist (completed)
```

### Source Code (repository root)

```text
src/
├── __init__.py          # Package marker
├── models/
│   ├── __init__.py      # Export Task
│   └── task.py          # Task dataclass with 4 attributes
├── services/
│   ├── __init__.py      # Export TaskService
│   └── task_service.py  # Business logic: CRUD, validation, ID generation
├── cli/
│   ├── __init__.py      # Export CLI
│   ├── menu.py          # Menu display and command routing
│   └── formatter.py     # Output formatting for task display
└── main.py              # Application entry point

tests/
├── __init__.py
├── integration/
│   ├── __init__.py
│   └── test_user_flows.py    # Optional: Test complete user scenarios
└── unit/
    ├── __init__.py
    ├── test_task_model.py     # Optional: Test Task validation
    └── test_task_service.py   # Optional: Test service methods

README.md                # Project documentation
CLAUDE.md                # Agent instructions (already exists)
.specify/                # Spec-Kit Plus configuration
```

**Structure Decision**: Single project structure (Option 1) selected because this is a standalone console application with no frontend/backend split or mobile components. The three-layer architecture (models/services/cli) provides clear separation of concerns while remaining simple enough for a ~200 LOC application. Tests directory included for optional automated testing but not required for Phase I validation (console testing sufficient per constitution).

## High-Level Architecture

### Architectural Pattern: Three-Layer Console Architecture

```text
┌─────────────────────────────────────────────┐
│            CLI Layer (User Interface)       │
│  - Menu display and navigation             │
│  - Input capture and validation            │
│  - Output formatting and display           │
│  - Command routing to service layer        │
└──────────────┬──────────────────────────────┘
               │ Calls methods
               ▼
┌─────────────────────────────────────────────┐
│         Service Layer (Business Logic)     │
│  - Task CRUD operations                    │
│  - ID generation (sequential integers)     │
│  - Input validation (title, ID existence)  │
│  - Error handling and messages             │
│  - In-memory task storage (dict)           │
└──────────────┬──────────────────────────────┘
               │ Uses
               ▼
┌─────────────────────────────────────────────┐
│          Model Layer (Data Structure)      │
│  - Task dataclass definition               │
│  - Four attributes: id, title, desc, status│
│  - Immutability enforcement (frozen id)    │
└─────────────────────────────────────────────┘
```

### Why This Architecture

**Separation of Concerns**: Each layer has a single responsibility
- CLI: User interaction only (no business logic)
- Service: Business rules and state management (no UI formatting)
- Model: Data structure definition (no behavior)

**Testability**: Each layer can be tested independently
- Model: Validate data structure and defaults
- Service: Test CRUD operations without CLI
- CLI: Test formatting and routing without service

**Maintainability**: Changes isolated to appropriate layer
- UI changes: Modify CLI only
- Business rule changes: Modify service only
- Data structure changes: Modify model, update service

**Scalability Path**: Easy to extend in future phases
- Add persistence: Inject repository into service
- Add web API: Replace CLI with REST endpoints
- Add validation: Extend model with validation methods

## Core Modules and Responsibilities

### 1. Model Layer: `src/models/task.py`

**Responsibility**: Define the Task data structure

**Design**:
- Python dataclass with four fields: `id: int`, `title: str`, `description: str`, `status: str`
- ID is immutable (set once during creation, never changed)
- Status is binary: "complete" or "incomplete"
- Default status: "incomplete"
- Title and description are mutable via service methods

**Why Dataclass**:
- Automatic `__init__`, `__repr__`, `__eq__` generation
- Type hints for clarity
- Less boilerplate than traditional class

**Interface**:
```python
@dataclass
class Task:
    id: int
    title: str
    description: str = ""
    status: str = "incomplete"
```

### 2. Service Layer: `src/services/task_service.py`

**Responsibility**: Manage task lifecycle and business logic

**State Management**:
- `_tasks: dict[int, Task]` - Dictionary mapping ID to Task (O(1) lookup)
- `_next_id: int` - Counter for sequential ID generation

**Core Methods**:
1. `create_task(title: str, description: str = "") -> Task`
   - Validates title (not empty/whitespace)
   - Generates next sequential ID
   - Creates Task object
   - Stores in dictionary
   - Returns created Task

2. `get_task(task_id: int) -> Task | None`
   - Returns Task if exists, None otherwise

3. `list_tasks() -> list[Task]`
   - Returns all tasks as list (ordered by ID)

4. `update_title(task_id: int, new_title: str) -> bool`
   - Validates title
   - Updates if task exists
   - Returns success status

5. `update_description(task_id: int, new_description: str) -> bool`
   - Updates description if task exists
   - Returns success status

6. `toggle_status(task_id: int) -> bool`
   - Switches complete ↔ incomplete
   - Returns success status

7. `delete_task(task_id: int) -> bool`
   - Removes task from dictionary
   - Returns success status

**Why Dictionary Storage**:
- O(1) lookup by ID (fast get/update/delete)
- Simple in-memory structure
- Easy to convert to list for display

### 3. CLI Layer: `src/cli/menu.py` and `src/cli/formatter.py`

**Responsibility**: Handle all user interaction

**menu.py** - Command routing:
- Display main menu (options 1-6 + 0 for exit)
- Capture user choice
- Route to appropriate handler function
- Display success/error messages
- Loop until exit

**Menu Options**:
1. Add Task → prompt for title and description
2. View All Tasks → display formatted list
3. View Task Details → prompt for ID, show full details
4. Update Task → submenu for title/description updates
5. Toggle Status → prompt for ID, toggle complete/incomplete
6. Delete Task → prompt for ID, confirm deletion
0. Exit → graceful termination

**formatter.py** - Output formatting:
- `format_task_list(tasks: list[Task]) -> str` - Formatted list with status indicators
- `format_task_details(task: Task) -> str` - Full task information display
- `format_error(message: str) -> str` - Error message formatting
- `format_success(message: str) -> str` - Success message formatting

**Why Separate Formatter**:
- Keeps menu.py focused on routing
- Output format changes don't affect logic
- Easier to test formatting independently

### 4. Entry Point: `src/main.py`

**Responsibility**: Application initialization and main loop

**Design**:
```python
def main():
    service = TaskService()
    cli = CLI(service)
    cli.run()  # Starts menu loop

if __name__ == "__main__":
    main()
```

**Why Minimal Entry Point**:
- Clear application startup
- Easy to extend with argument parsing later
- Service instantiation visible and controllable

## Data Flow Between Components

### Flow 1: Create Task (Happy Path)

```text
User → CLI.menu → CLI.handle_add_task()
  ↓
  Prompts for title: "Buy groceries"
  Prompts for description: "Milk, eggs, bread"
  ↓
  CLI → TaskService.create_task("Buy groceries", "Milk, eggs, bread")
    ↓
    Service validates title (not empty) ✓
    Service generates ID: 1 (next_id++)
    Service creates: Task(1, "Buy groceries", "Milk, eggs, bread", "incomplete")
    Service stores: tasks[1] = task
    Service returns: Task object
  ↓
  CLI formats success: "Task #1 created successfully"
  CLI returns to main menu
```

### Flow 2: View All Tasks

```text
User → CLI.menu → CLI.handle_view_all()
  ↓
  CLI → TaskService.list_tasks()
    ↓
    Service returns: list(tasks.values())
  ↓
  CLI → Formatter.format_task_list(tasks)
    ↓
    Formatter generates:
    "ID | Status | Title
     1  | [ ]    | Buy groceries
     2  | [✓]    | Write report
     3  | [ ]    | Call dentist"
  ↓
  CLI displays formatted output
  CLI returns to main menu
```

### Flow 3: Toggle Status (Error Path)

```text
User → CLI.menu → CLI.handle_toggle_status()
  ↓
  Prompts for ID: "99"
  ↓
  CLI → TaskService.toggle_status(99)
    ↓
    Service checks: 99 in tasks? → False
    Service returns: False
  ↓
  CLI formats error: "Error: Task #99 not found"
  CLI displays error
  CLI returns to main menu
```

### Flow 4: Update Title

```text
User → CLI.menu → CLI.handle_update()
  ↓
  Prompts for ID: "1"
  Shows submenu: 1) Update Title, 2) Update Description
  User selects: 1
  Prompts for new title: "Buy groceries URGENT"
  ↓
  CLI → TaskService.update_title(1, "Buy groceries URGENT")
    ↓
    Service validates title (not empty) ✓
    Service checks: 1 in tasks? → True
    Service updates: tasks[1].title = "Buy groceries URGENT"
    Service returns: True
  ↓
  CLI formats success: "Task #1 title updated"
  CLI returns to main menu
```

### Flow 5: Delete Task

```text
User → CLI.menu → CLI.handle_delete()
  ↓
  Prompts for ID: "2"
  Prompts for confirmation: "Delete task #2: 'Write report'? (y/n)"
  User enters: "y"
  ↓
  CLI → TaskService.delete_task(2)
    ↓
    Service checks: 2 in tasks? → True
    Service executes: del tasks[2]
    Service returns: True
  ↓
  CLI formats success: "Task #2 deleted"
  CLI returns to main menu
```

## CLI Interaction Design

### Main Menu Display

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

### Input Validation Strategy

**Principle**: Validate early, fail clearly, recover gracefully

1. **Menu Choice Validation**:
   - Accept only 0-6
   - Non-numeric input: "Invalid input. Please enter a number (0-6)."
   - Out of range: "Invalid choice. Please enter a number between 0 and 6."

2. **Task ID Validation**:
   - Accept only integers
   - Non-numeric: "Invalid input. Task ID must be a number."
   - Valid format but not found: "Task #X not found."

3. **Title Validation**:
   - Empty string: "Title cannot be empty."
   - Whitespace only: "Title cannot be empty." (after trimming)
   - Valid: Accept and trim whitespace

4. **Description Validation**:
   - Always valid (can be empty)
   - Trim whitespace

**Error Recovery**: After any error, display message and return to main menu (user can retry)

### Output Formatting Standards

**Task List Format** (when viewing all tasks):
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
```

**Task Details Format** (when viewing single task):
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

**Status Indicators**:
- Complete: `[✓]` (check mark)
- Incomplete: `[ ]` (empty box)

**Empty List Message**:
```text
========================================
           YOUR TASKS (0)
========================================

No tasks yet. Use option 1 to add your first task!
```

## Error Handling Strategy

### Error Categories and Responses

1. **User Input Errors** (expected, recoverable):
   - Invalid menu choice → Clear message, re-prompt
   - Invalid task ID → "Task #X not found", return to menu
   - Empty title → "Title cannot be empty", re-prompt
   - Non-numeric ID → "Please enter a valid number", re-prompt

2. **Validation Errors** (business rule violations):
   - Whitespace-only title → "Title cannot be empty"
   - Duplicate ID (should never happen) → Log error, use next ID

3. **System Errors** (unexpected):
   - KeyboardInterrupt (Ctrl+C) → "Exiting...", graceful shutdown
   - Any uncaught exception → Display error, log to console, exit cleanly

### Error Message Format

**Pattern**: `[ERROR] {Context}: {Problem} → {Suggested Action}`

Examples:
- `[ERROR] Add Task: Title cannot be empty → Please provide a task title`
- `[ERROR] Toggle Status: Task #99 not found → Use option 2 to see available tasks`
- `[ERROR] Invalid Input: Expected a number → Please enter a number between 0 and 6`

### Validation Layer Placement

**Input Validation** (CLI Layer):
- Menu choice range (0-6)
- Numeric input for IDs
- Non-empty strings

**Business Validation** (Service Layer):
- Title not empty/whitespace after trimming
- Task ID exists in storage
- Status is valid value

**Why This Split**:
- CLI catches syntax errors early (wrong type, wrong range)
- Service catches semantic errors (business rule violations)
- Service methods can be called from other interfaces later (API, GUI) with same validation

### Error Recovery Flow

```text
User enters invalid input
  ↓
CLI validates format → FAIL
  ↓
Display error message with specific problem
  ↓
Return to main menu (or re-prompt if in multi-step operation)
  ↓
User tries again with valid input
```

**No Crashes**: All expected errors caught and handled gracefully per SC-003 (100% clear error messages)

## Task Lifecycle Flow

### State Diagram

```text
                    [START]
                       ↓
                 User adds task
                       ↓
              ┌─────────────────┐
              │   INCOMPLETE    │ ← Default state
              │    status=" "   │
              └─────────────────┘
                  ↓         ↑
    User toggles  │         │  User toggles
       status     │         │     status
                  ↓         ↑
              ┌─────────────────┐
              │    COMPLETE     │
              │   status="✓"    │
              └─────────────────┘
                       ↓
                User deletes task
                       ↓
                [REMOVED FROM MEMORY]
```

### Lifecycle Events

1. **Creation** (`create_task`):
   - Trigger: User selects "Add New Task"
   - Validation: Title not empty
   - Side effects: ID assigned, stored in dictionary
   - Initial state: status="incomplete"

2. **View** (`get_task`, `list_tasks`):
   - Trigger: User selects view option
   - Validation: ID exists (for single view)
   - Side effects: None (read-only)
   - State: Unchanged

3. **Update Title** (`update_title`):
   - Trigger: User selects "Update Task" → "Update Title"
   - Validation: ID exists, new title not empty
   - Side effects: Title field changed
   - State: ID, description, status unchanged

4. **Update Description** (`update_description`):
   - Trigger: User selects "Update Task" → "Update Description"
   - Validation: ID exists
   - Side effects: Description field changed
   - State: ID, title, status unchanged

5. **Toggle Status** (`toggle_status`):
   - Trigger: User selects "Toggle Status"
   - Validation: ID exists
   - Side effects: Status flipped (incomplete ↔ complete)
   - State: ID, title, description unchanged

6. **Deletion** (`delete_task`):
   - Trigger: User selects "Delete Task", confirms
   - Validation: ID exists
   - Side effects: Task removed from dictionary
   - State: Task no longer exists

### Immutability Rules

**Immutable**:
- Task ID (assigned at creation, never changes)

**Mutable**:
- Title (via `update_title`)
- Description (via `update_description`)
- Status (via `toggle_status`)

**Why ID Immutability**:
- Stable references for user (always refer to same task)
- No risk of duplicate IDs
- Simplifies dictionary storage (key never changes)

### ID Generation Strategy

**Algorithm**: Sequential integer counter

**Implementation**:
```text
class TaskService:
    _next_id: int = 1  # Starts at 1

    def create_task(title, desc):
        id = self._next_id
        self._next_id += 1
        task = Task(id, title, desc, "incomplete")
        self._tasks[id] = task
        return task
```

**Properties**:
- Unique: Each task gets distinct ID
- Predictable: IDs are 1, 2, 3, 4... (user-friendly)
- Monotonic: IDs always increase (never reuse deleted IDs)

**Why Not Reuse Deleted IDs**:
- Simpler logic (no tracking of gaps)
- Avoids user confusion (ID 5 always refers to same task in conversation)
- Performance not a concern (integer counter is O(1))

**Edge Case**: Large ID numbers
- If next_id reaches 2^63 - 1 (Python int max): Unlikely in single session
- Mitigation: Not needed for Phase I (in-memory session scope)
- Future: Could reset counter each session, or use UUID

## Implementation Order

### Phase 0: Foundation (Define Structure)
1. Create `src/` directory structure
2. Add `__init__.py` files to packages
3. Set up `main.py` entry point skeleton

### Phase 1: Model Layer (Data Structure)
1. Define `Task` dataclass in `src/models/task.py`
2. Add type hints and default values
3. Verify dataclass behavior (create instance, check defaults)

### Phase 2: Service Layer (Business Logic)
1. Implement `TaskService.__init__` with empty dictionary
2. Implement `create_task` with ID generation
3. Implement `get_task` for retrieval
4. Implement `list_tasks` for all tasks
5. Implement `update_title` and `update_description`
6. Implement `toggle_status`
7. Implement `delete_task`
8. Add validation logic (title not empty, ID exists)

### Phase 3: CLI Layer - Basic (Core Commands)
1. Implement `Formatter.format_task_list`
2. Implement `Formatter.format_task_details`
3. Implement `Menu.display_main_menu`
4. Implement `Menu.handle_add_task` (P1)
5. Implement `Menu.handle_view_all` (P1)
6. Implement `Menu.handle_view_details` (P1)
7. Wire up main loop in `main.py`

### Phase 4: CLI Layer - Advanced (Extended Commands)
1. Implement `Menu.handle_toggle_status` (P2)
2. Implement `Menu.handle_update` (P3)
3. Implement `Menu.handle_delete` (P4)
4. Add input validation for all commands
5. Add error message formatting

### Phase 5: Polish (Error Handling & UX)
1. Add comprehensive error messages
2. Implement graceful exit handling (KeyboardInterrupt)
3. Add confirmation prompts (e.g., delete confirmation)
4. Refine output formatting and spacing
5. Add empty list handling

### Phase 6: Validation (Console Testing)
1. Test User Story 1 (P1) - Create and View
2. Test User Story 2 (P2) - Toggle Status
3. Test User Story 3 (P3) - Update Info
4. Test User Story 4 (P4) - Delete
5. Test all 7 edge cases from spec
6. Verify all 17 functional requirements
7. Validate all 6 success criteria

**Why This Order**:
- Bottom-up: Model → Service → CLI (dependencies flow upward)
- Core first: P1 features before P2-P4 (viable MVP after Phase 3)
- Validation last: All code complete before comprehensive testing

## Why This Structure Is Optimal

### For Clean Code (Principle III)

1. **Single Responsibility**:
   - Task: Only data structure
   - TaskService: Only business logic
   - CLI: Only user interaction
   - Each module <100 LOC

2. **Separation of Concerns**:
   - Models have no business logic
   - Services have no UI code
   - CLI has no business rules
   - Easy to locate and modify code

3. **No God Objects**:
   - No single class doing everything
   - TaskService ~150 LOC (7 methods)
   - Menu ~100 LOC (routing only)
   - Formatter ~50 LOC (pure functions)

### For Scalability

1. **Easy to Add Features**:
   - New command: Add menu option + handler
   - New field: Add to Task dataclass, update service
   - New validation: Add to service method

2. **Easy to Change Storage**:
   - Replace dictionary with database
   - Only TaskService changes
   - CLI and Model unchanged

3. **Easy to Add Interface**:
   - Add web API alongside CLI
   - Both use same TaskService
   - No business logic duplication

4. **Easy to Add Persistence** (future):
   - Inject repository into TaskService
   - Repository handles save/load
   - Service logic unchanged

### For Testability (Principle IV)

1. **Console Testability**:
   - Every user story has step-by-step test
   - Run app, follow steps, verify output
   - No mocking needed for Phase I validation

2. **Unit Testability** (optional):
   - Test Task creation: `Task(1, "title", "", "incomplete")`
   - Test service logic: `service.create_task("title")` → verify ID
   - Test formatting: `format_task_list([tasks])` → verify output

3. **Integration Testability** (optional):
   - Test complete flow: add → view → toggle → delete
   - No database, no external dependencies
   - Fast, deterministic tests

### For Maintainability

1. **Clear Module Boundaries**:
   - Change UI: Only touch CLI
   - Change logic: Only touch Service
   - Change data: Only touch Model + Service

2. **Type Hints**:
   - Clear contracts: `create_task(title: str) -> Task`
   - IDE support for refactoring
   - Catch errors before runtime

3. **Small Files**:
   - task.py: 15 LOC (dataclass)
   - task_service.py: 150 LOC (7 methods)
   - menu.py: 100 LOC (routing)
   - formatter.py: 50 LOC (formatters)
   - main.py: 10 LOC (entry point)
   - Total: ~325 LOC

4. **No External Dependencies**:
   - Standard library only
   - No version conflicts
   - Easy to deploy and run

### For Constitution Compliance

1. **Console-First** (I): CLI layer is primary interface
2. **In-Memory** (II): Dictionary storage, no persistence
3. **Clean Code** (III): Single responsibility, organized modules
4. **Test-Driven** (IV): Console testable per user stories
5. **Pythonic** (V): Dataclasses, type hints, PEP 8, standard library
6. **Spec-Driven** (VI): Every design decision traces to spec requirement

**Conclusion**: This three-layer architecture balances simplicity (appropriate for ~300 LOC) with clean separation of concerns (ready for future extension). It follows constitution principles, meets all spec requirements, and provides clear path from model to service to CLI.
