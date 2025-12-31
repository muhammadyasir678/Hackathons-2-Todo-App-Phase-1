---
id: 0003
title: Todo App Task Generation
stage: tasks
date: 2025-12-30
surface: agent
model: claude-sonnet-4-5-20250929
feature: 001-todo-app-core
branch: 001-todo-app-core
user: yasirtanoli
command: sp.tasks
labels: ["tasks", "implementation", "breakdown", "phase-1"]
links:
  spec: specs/001-todo-app-core/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/001-todo-app-core/tasks.md
tests:
  - Manual console testing per constitution (automated tests optional)
---

## Prompt

```text
Break the implementation plan into clear, ordered development tasks.

Each task must include:
- Task name
- Purpose
- Input/Output expectations
- Dependencies (if any)

Example:
- Create Task model
- Implement in-memory store
- Build CLI menu
- Implement add/update/delete logic
- Implement status toggle
- Integrate and test flow

Tasks must be:
- Atomic
- AI-executable
- Ordered logically
- Fully covering all spec requirements
```

## Response snapshot

Created comprehensive task breakdown with 50 tasks organized into 7 phases:

**Phase 1: Setup (6 tasks)**
- Directory structure creation (src/, models/, services/, cli/)
- Package markers (__init__.py files)
- Entry point skeleton (main.py)

**Phase 2: Foundational (6 tasks)** - BLOCKING for all stories
- Task dataclass (id, title, description, status) with type hints and defaults
- TaskService core methods (create_task, get_task, list_tasks)
- Sequential ID generation strategy

**Phase 3: User Story 1 - Create and View Tasks (13 tasks) 🎯 MVP**
- Formatter class (format_task_list, format_task_details, error/success messages)
- CLI class with TaskService dependency injection
- Menu display and input validation (0-6 options)
- handle_add_task with title validation (not empty/whitespace)
- handle_view_all with formatted list display
- handle_view_details with ID validation
- Main loop wiring and KeyboardInterrupt handling

**Phase 4: User Story 2 - Toggle Status (6 tasks)**
- TaskService update_title, update_description, toggle_status methods
- handle_toggle_status CLI handler
- Success messages with status indicators ([✓]/[ ])
- Error handling for "Task #X not found"

**Phase 5: User Story 3 - Update Info (5 tasks)**
- handle_update with submenu (Title/Description/Cancel)
- Update title flow with validation
- Update description flow
- Error handling for invalid IDs

**Phase 6: User Story 4 - Delete (6 tasks)**
- TaskService.delete_task method
- handle_delete with confirmation prompt (y/n)
- Confirmation logic (case-insensitive)
- Success and error messages

**Phase 7: Polish & Cross-Cutting (8 tasks)**
- Output formatting refinement
- Empty list handling
- Comprehensive error messages
- Edge case testing (7 scenarios)
- Performance verification (<1s response)
- PEP 8 compliance check
- Final end-to-end validation
- 17 FR and 6 SC checklist verification

**Task Format Compliance**: All 50 tasks follow exact checklist format:
- `- [ ]` checkbox prefix
- Sequential ID (T001-T050)
- `[P]` parallel marker where applicable
- `[US1/US2/US3/US for user story phases4]` story label
- Exact file paths in descriptions

**Parallel Opportunities Identified**:
- Setup: 4 parallel tasks (T002-T005)
- Foundational: 2 parallel tasks (T007-T008)
- User Story 1 Formatter: 3 parallel tasks (T013-T015)
- Polish: 4 parallel tasks (T043-T044, T046, T048-T049)

**Distribution by Story**:
- US1: 25 tasks (includes foundation for all stories)
- US2: 6 tasks
- US3: 5 tasks
- US4: 6 tasks
- Setup: 6 tasks
- Polish: 8 tasks

**Key Design Decisions Applied**:
- Three-layer architecture (Model-Service-CLI)
- Dictionary storage (dict[int, Task]) for O(1) operations
- Sequential integer IDs starting at 1
- Two-layer validation (CLI format + Service business rules)
- Python 3.13 dataclass for Task model
- Standard library only (no external dependencies)

## Outcome

- ✅ Impact: Complete, executable task breakdown ready for implementation; 50 atomic tasks covering all 17 FRs and 4 user stories with clear dependencies
- 🧪 Tests: Manual console testing per constitution; each user story has independent test criteria; 7 edge cases identified for validation
- 📁 Files: Created specs/001-todo-app-core/tasks.md (50 tasks, 7 phases, organized by user story)
- 🔁 Next prompts: /sp.implement to execute tasks, or manual implementation following task order
- 🧠 Reflection: Bottom-up approach (Setup→Foundation→US1→US2→US3→US4→Polish) ensures each story builds on stable foundation; US1 delivers viable MVP after Phase 3; parallel opportunities reduce total timeline

## Evaluation notes (flywheel)

- Failure modes observed: None - all tasks trace to spec requirements, no gaps identified
- Graders run and results (PASS/FAIL): Task format validation PASS (50/50 tasks follow checklist format), Spec coverage PASS (17 FRs + 6 SCs + 7 edge cases covered)
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A
