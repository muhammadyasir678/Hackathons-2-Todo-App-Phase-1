---

description: "Task list for Todo App Core Functionality implementation"
---

# Tasks: Todo App Core Functionality

**Input**: Design documents from `/specs/001-todo-app-core/`
**Prerequisites**: plan.md, spec.md, data-model.md, contracts/cli-interface.md, research.md

**Tests**: Manual console testing is the primary validation method per constitution (automated tests optional)

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies on incomplete tasks)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3, US4)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- All paths shown below assume single project structure per plan.md

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and directory structure

- [ ] T001 Create src/ directory structure per implementation plan
- [ ] T002 Create src/__init__.py package marker
- [ ] T003 [P] Create src/models/ directory with __init__.py
- [ ] T004 [P] Create src/services/ directory with __init__.py
- [ ] T005 [P] Create src/cli/ directory with __init__.py
- [ ] T006 Create src/main.py entry point skeleton with if __name__ == "__main__" guard

**Checkpoint**: Directory structure created, ready for package imports

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core data structure that ALL user stories depend on

**CRITICAL**: All user stories require the Task model and TaskService foundation

- [ ] T007 [P] [US1] Create Task dataclass in src/models/task.py with 4 attributes (id, title, description, status)
- [ ] T008 [P] [US1] Add type hints and default values to Task dataclass (description="", status="incomplete")
- [ ] T009 [US1] Implement TaskService in src/services/task_service.py with __init__ (empty dict, _next_id=1)
- [ ] T010 [US1] Implement TaskService.create_task() with sequential ID generation
- [ ] T011 [US1] Implement TaskService.get_task() for single task retrieval (returns Task | None)
- [ ] T012 [US1] Implement TaskService.list_tasks() returning list of all tasks

**Checkpoint**: Foundation ready - Model and core Service methods complete. User stories can now proceed in parallel.

---

## Phase 3: User Story 1 - Create and View Tasks (Priority: P1) 🎯 MVP

**Goal**: Users can add new tasks with title and description, and view all tasks in a list. This delivers the core value proposition - a minimal viable todo application.

**Independent Test**: Launch application, add 3-5 tasks with different titles/descriptions, then view task list to confirm all appear with correct IDs and status "[ ]".

### Implementation for User Story 1

- [ ] T013 [P] [US1] Create Formatter class in src/cli/formatter.py with format_task_list() method
- [ ] T014 [P] [US1] Implement format_task_details() in src/cli/formatter.py for single task display
- [ ] T015 [P] [US1] Implement format_error() and format_success() in src/cli/formatter.py
- [ ] T016 [US1] Create CLI class in src/cli/menu.py with TaskService dependency injection
- [ ] T017 [US1] Implement display_main_menu() showing options 0-6 per cli-interface.md
- [ ] T018 [US1] Implement input validation for menu choice (0-6, numeric check)
- [ ] T019 [US1] Implement handle_add_task() prompting for title (required) and description (optional)
- [ ] T020 [US1] Implement title validation (cannot be empty/whitespace-only) per FR-013
- [ ] T021 [US1] Implement handle_view_all() displaying formatted task list
- [ ] T022 [US1] Implement handle_view_details() prompting for task ID and showing full details
- [ ] T023 [US1] Implement ID validation (numeric check) per FR-011
- [ ] T024 [US1] Wire up main() in src/main.py to create TaskService, CLI, and run menu loop
- [ ] T025 [US1] Add error handling for KeyboardInterrupt (graceful exit)

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently. This is the MVP.

### Manual Validation for User Story 1

1. Run application: `python src/main.py`
2. Select option 1, enter title "Buy groceries", description "Milk, eggs, bread"
3. Verify success message shows "Task #1 created"
4. Create 2 more tasks with different data
5. Select option 2, verify all 3 tasks shown with IDs 1-3 and "[ ]" status
6. Select option 3, enter ID "1", verify full details displayed
7. Select option 0, verify graceful exit

---

## Phase 4: User Story 2 - Mark Tasks Complete or Incomplete (Priority: P2)

**Goal**: Users can toggle task status between complete and incomplete to track progress.

**Independent Test**: Create tasks (using US1 functionality), mark some complete, view list to confirm status changes, then mark complete task incomplete to verify toggle works both directions.

### Implementation for User Story 2

- [ ] T026 [US1] Implement TaskService.update_title() with validation (title not empty)
- [ ] T027 [US1] Implement TaskService.update_description() (any description allowed)
- [ ] T028 [US1] Implement TaskService.toggle_status() flipping complete ↔ incomplete
- [ ] T029 [US2] Implement handle_toggle_status() in src/cli/menu.py prompting for task ID
- [ ] T030 [US2] Add success message showing new status with indicator ([✓] or [ ])
- [ ] T031 [US2] Add "Task #X not found" error handling per FR-011, FR-012

**Checkpoint**: User Story 2 complete. Toggle status now works bidirectionally.

### Manual Validation for User Story 2

1. Create task with ID 5 (should show "[ ]" incomplete)
2. Select option 5, enter ID "5"
3. Verify success message shows "marked as complete [✓]"
4. View all tasks, verify task #5 shows "[✓]"
5. Select option 5 again, enter ID "5"
6. Verify success message shows "marked as incomplete [ ]"
7. Try toggle with invalid ID (999), verify error message

---

## Phase 5: User Story 3 - Update Task Information (Priority: P3)

**Goal**: Users can update task title or description after creation to correct mistakes or add details.

**Independent Test**: Create task, update title only, verify change, update description only, verify change, ensure ID and status remain unchanged.

### Implementation for User Story 3

- [ ] T032 [US3] Implement handle_update() in src/cli/menu.py with submenu (Update Title, Update Description, Cancel)
- [ ] T033 [US3] Implement update title flow: prompt for ID, prompt for new title, validate, call service
- [ ] T034 [US3] Implement update description flow: prompt for ID, prompt for new description, call service
- [ ] T035 [US3] Add title validation (cannot be empty/whitespace-only) per FR-013
- [ ] T036 [US3] Add "Task #X not found" error handling for both update operations

**Checkpoint**: User Story 3 complete. Task title and description are mutable.

### Manual Validation for User Story 3

1. Create task with ID 7, title "Meeting", description "Team sync"
2. Select option 4, enter ID "7", select "1" (Update Title)
3. Enter new title "Project Meeting"
4. Verify success message
5. View task details, confirm title changed to "Project Meeting", description still "Team sync"
6. Select option 4, enter ID "7", select "2" (Update Description)
7. Enter new description "Weekly sync with project team"
8. View task details, confirm description updated, title unchanged

---

## Phase 6: User Story 4 - Delete Unwanted Tasks (Priority: P4)

**Goal**: Users can delete tasks they no longer need to keep the list relevant.

**Independent Test**: Create several tasks, delete one by ID, view list to confirm it's gone, attempt to delete again to verify error handling, ensure other tasks remain intact.

### Implementation for User Story 4

- [ ] T037 [US1] Implement TaskService.delete_task() removing task from dictionary
- [ ] T038 [US4] Implement handle_delete() in src/cli/menu.py prompting for task ID
- [ ] T039 [US4] Add confirmation prompt: "Delete task #X: 'Title'? (y/n)"
- [ ] T040 [US4] Implement confirmation logic (case-insensitive y/yes to confirm, anything else cancels)
- [ ] T041 [US4] Add "Task #X not found" error handling per FR-011, FR-012
- [ ] T042 [US4] Add "Deletion cancelled" message for user-initiated cancellation

**Checkpoint**: All 4 user stories complete. Full CRUD functionality available.

### Manual Validation for User Story 4

1. Create task with ID 9, title "Write report"
2. Select option 6, enter ID "9"
3. Verify confirmation prompt appears
4. Enter "n", verify "Deletion cancelled" message
5. Select option 6 again, enter ID "9"
6. Enter "y", verify success message
7. View all tasks, verify task #9 gone
8. Try to delete task #9 again, verify "Task #9 not found" error

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories and finalize UX

- [ ] T043 [P] Refine output formatting for all display methods (consistent headers, spacing)
- [ ] T044 [P] Add empty list handling (display friendly message when no tasks exist)
- [ ] T045 Add comprehensive error messages for all failure scenarios per FR-012
- [ ] T046 [P] Test all 7 edge cases from spec (empty title, whitespace title, long text, all deleted, invalid ID type, empty values, large IDs)
- [ ] T047 [P] Verify <1 second response time for all operations (NFR-002)
- [ ] T048 Verify PEP 8 compliance across all files (NFR-003)
- [ ] T049 [P] Final console testing of all 4 user stories end-to-end
- [ ] T050 [P] Verify all 17 functional requirements are met (checklist validation)

**Checkpoint**: All polish complete. Application ready for demonstration.

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phases 3-6)**: All depend on Foundational phase completion
  - User stories can proceed in parallel after Phase 2 (if staffed)
  - Or sequentially in priority order: US1 → US2 → US3 → US4
- **Polish (Phase 7)**: Depends on all user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Phase 2 - No dependencies on other stories. Delivers MVP.
- **User Story 2 (P2)**: Can start after Phase 2 - May integrate with US1 but independently testable
- **User Story 3 (P3)**: Can start after Phase 2 - May integrate with US1/US2 but independently testable
- **User Story 4 (P4)**: Can start after Phase 2 - May integrate with US1-US3 but independently testable

### Within Each User Story

- Models before services (completed in Phase 2)
- Services before CLI handlers
- Core implementation before polish
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel (T001-T006)
- Foundational tasks marked [P] can run in parallel (T007-T008)
- Once Foundational phase completes, all user stories can start in parallel:
  - Developer A: User Story 1 (P1) - Core commands
  - Developer B: User Story 2 (P2) - Status toggle
  - Developer C: User Story 3 (P3) - Update
  - Developer D: User Story 4 (P4) - Delete
- All formatter tasks marked [P] can run in parallel (T013-T015)

---

## Parallel Execution Examples

### Example 1: Foundational Phase (Can do in parallel)

```bash
Task: T003 [P] Create src/models/ directory with __init__.py
Task: T004 [P] Create src/services/ directory with __init__.py
Task: T005 [P] Create src/cli/ directory with __init__.py
```

### Example 2: User Story 1 (After Foundation, can do in parallel)

```bash
Task: T013 [P] [US1] Create Formatter class in src/cli/formatter.py
Task: T014 [P] [US1] Implement format_task_details() in src/cli/formatter.py
Task: T015 [P] [US1] Implement format_error() and format_success() in src/cli/formatter.py
Task: T016 [US1] Create CLI class in src/cli/menu.py (depends on T009)
```

### Example 3: User Story 2 (After Foundation)

```bash
Task: T026 [US1] Implement TaskService.update_title() (depends on T009)
Task: T027 [US1] Implement TaskService.update_description() (depends on T009)
Task: T028 [US1] Implement TaskService.toggle_status() (depends on T009)
Task: T029 [US2] Implement handle_toggle_status() (depends on T016, T028)
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup (T001-T006)
2. Complete Phase 2: Foundational (T007-T012)
3. Complete Phase 3: User Story 1 (T013-T025)
4. **STOP and VALIDATE**: Test User Story 1 independently
5. **Result**: Working todo app with create and view capabilities

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Add User Story 4 → Test independently → Deploy/Demo
6. Polish → Final deploy
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 4
3. Stories complete and integrate independently
4. Team does Polish phase together
5. Final validation and demo

---

## Quick Reference: Task Count Summary

| Phase | Description | Task Count | Story |
|-------|-------------|------------|-------|
| Phase 1 | Setup | 6 tasks | N/A |
| Phase 2 | Foundational | 6 tasks | US1 |
| Phase 3 | User Story 1 (P1) - MVP | 13 tasks | US1 |
| Phase 4 | User Story 2 (P2) | 6 tasks | US2 |
| Phase 5 | User Story 3 (P3) | 5 tasks | US3 |
| Phase 6 | User Story 4 (P4) | 6 tasks | US4 |
| Phase 7 | Polish | 8 tasks | Cross-cutting |
| **Total** | **All Phases** | **50 tasks** | **4 stories** |

### Task Distribution by User Story

- **US1 (Create and View)**: 25 tasks (T007-T025, includes foundation for all stories)
- **US2 (Toggle Status)**: 6 tasks (T026-T031, plus foundation in T028)
- **US3 (Update Info)**: 5 tasks (T032-T036, plus foundation in T026-T027)
- **US4 (Delete)**: 6 tasks (T037-T042, plus foundation in T037)
- **Setup (T001-T006)**: 6 tasks (infrastructure)
- **Polish (T043-T050)**: 8 tasks (cross-cutting)

### Parallel Opportunities

- **Setup Phase**: 4 parallel tasks (T002-T005)
- **Foundational Phase**: 2 parallel tasks (T007-T008)
- **User Story 1 Formatter**: 3 parallel tasks (T013-T015)
- **Polish Phase**: 4 parallel tasks (T043-T044, T046, T048-T049)

---

## Notes

- **[P] tasks**: Different files, no dependencies on incomplete tasks
- **[Story] label**: Maps task to specific user story for traceability
- Each user story is independently completable and testable
- Manual console testing is sufficient for Phase I validation per constitution
- Verify tasks fail before implementing (not applicable for implementation tasks)
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence

---

## Success Criteria Validation

After completing all tasks, verify:

- [ ] SC-001: Users can create a new task and see it in the list within 30 seconds
- [ ] SC-002: Users can complete all five core operations (add, view, update status, update info, delete) in a single session without application crashes
- [ ] SC-003: Invalid inputs produce clear error messages instead of crashes or unclear behavior 100% of the time
- [ ] SC-004: Users can distinguish between complete and incomplete tasks at a glance through visual status indicators ([✓] and [ ])
- [ ] SC-005: Task IDs remain unique and stable throughout the application session
- [ ] SC-006: All task data (title, description, status) persists correctly during the application session and displays accurately on every view operation

**All 6 Success Criteria must pass before Phase I is complete.**
