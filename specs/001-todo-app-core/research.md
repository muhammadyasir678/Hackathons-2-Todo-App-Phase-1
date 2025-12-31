# Research: Todo App Core Functionality

**Feature**: 001-todo-app-core
**Date**: 2025-12-30
**Purpose**: Research Python 3.13+ patterns, dataclass usage, and console application best practices

## Technical Decisions

### 1. Python 3.13+ Features

**Decision**: Use Python 3.13 standard library features without external dependencies

**Research Findings**:
- Python 3.13 includes enhanced type hinting with `|` union syntax (e.g., `Task | None`)
- Dataclasses remain the recommended approach for simple data containers
- Standard library provides all needed functionality: input/output, string manipulation, data structures
- No need for external packages like `click` for simple menu-driven CLI

**Alternatives Considered**:
- **External CLI frameworks** (click, argparse): Rejected - menu-driven app doesn't need command-line parsing
- **Pydantic models**: Rejected - adds external dependency, dataclasses sufficient for validation needs
- **Python 3.11/3.12**: Rejected - constitution mandates 3.13+

**Rationale**: Constitution requires standard library only (NFR-007), Python 3.13+ provides modern syntax for clean code

### 2. Data Structure for Task Storage

**Decision**: Dictionary (`dict[int, Task]`) for primary storage

**Research Findings**:
- Dictionary provides O(1) lookup by ID (critical for get/update/delete operations)
- Converting `dict.values()` to list for display is O(n) but acceptable for small datasets
- Python dictionaries maintain insertion order (Python 3.7+), so tasks display in creation order
- No need for specialized data structures (OrderedDict, collections)

**Alternatives Considered**:
- **List of Task objects**: Rejected - O(n) lookup by ID is inefficient
- **Two structures (list + dict)**: Rejected - adds complexity, synchronization issues
- **Database/ORM**: Rejected - violates in-memory requirement (Principle II)

**Rationale**: Dictionary balances fast lookup (O(1)) with simple conversion to ordered list for display

### 3. Dataclass vs Traditional Class

**Decision**: Use `@dataclass` decorator for Task model

**Research Findings**:
- Dataclasses auto-generate `__init__`, `__repr__`, `__eq__` methods
- Default values work naturally: `description: str = ""`
- Type hints are required and enforced by dataclass
- Immutability can be achieved with `frozen=True` (not needed for Task)
- Less boilerplate than traditional class (no manual `__init__`)

**Alternatives Considered**:
- **Traditional class with manual `__init__`**: Rejected - more boilerplate, less Pythonic
- **NamedTuple**: Rejected - immutable by default, we need mutable title/description/status
- **Dictionary**: Rejected - no type safety, no IDE support

**Rationale**: Dataclasses are Pythonic (PEP 557), reduce boilerplate, provide type hints

### 4. ID Generation Strategy

**Decision**: Sequential integer counter starting at 1

**Research Findings**:
- Integer IDs are user-friendly (easy to remember and type)
- Sequential IDs (1, 2, 3...) are predictable and intuitive
- Python integers are unbounded (no overflow risk in practice)
- Counter is simple to implement: `_next_id += 1`

**Alternatives Considered**:
- **UUID**: Rejected - not user-friendly for console input (long, complex strings)
- **Reuse deleted IDs**: Rejected - adds complexity, risks user confusion
- **Hash-based IDs**: Rejected - unpredictable, harder to type

**Rationale**: Sequential integers are simplest, most user-friendly, and sufficient for in-memory session scope

### 5. Console I/O Approach

**Decision**: Use built-in `input()` and `print()` functions

**Research Findings**:
- `input(prompt)` provides blocking input with prompt display
- `print()` handles all output formatting needs
- No need for curses, rich, or other terminal libraries for menu-driven app
- ANSI escape codes available for colors if needed (not required by spec)

**Alternatives Considered**:
- **Rich library**: Rejected - external dependency, overkill for simple menu
- **Curses**: Rejected - complex API, not needed for line-by-line interface
- **Prompt Toolkit**: Rejected - external dependency, adds complexity

**Rationale**: Built-in functions meet all requirements, no external dependencies needed

### 6. Input Validation Strategy

**Decision**: Two-layer validation (CLI format validation + Service business validation)

**Research Findings**:
- CLI validates input types and formats (numeric, non-empty)
- Service validates business rules (title not whitespace, ID exists)
- Exception handling: Use try/except for format errors, return bool for business validation
- Clear error messages at both layers

**Alternatives Considered**:
- **Single validation layer**: Rejected - mixes concerns, harder to reuse service with other interfaces
- **External validation library** (cerberus, marshmallow): Rejected - external dependency, overkill
- **Schema validation**: Rejected - unnecessary complexity for simple validation

**Rationale**: Two layers separate concerns, service can be reused with different interfaces (future API/GUI)

### 7. Error Handling Philosophy

**Decision**: Fail fast with clear messages, return to menu (graceful recovery)

**Research Findings**:
- Expected errors (invalid input, not found): Display message, continue execution
- Unexpected errors (KeyboardInterrupt): Catch, display message, exit gracefully
- No silent failures: Every error produces user-visible message
- Error format: `[ERROR] {Context}: {Problem} → {Suggested Action}`

**Alternatives Considered**:
- **Silent failures**: Rejected - violates SC-003 (clear error messages)
- **Exception-based flow control**: Rejected - anti-pattern, harder to follow
- **Retry loops**: Rejected - annoying UX, better to return to menu

**Rationale**: Clear errors + graceful recovery provides best UX per NFR-005 (handle errors gracefully)

### 8. Module Organization

**Decision**: Three-layer architecture (models/services/cli)

**Research Findings**:
- Common Python pattern for console apps
- Clear separation: data (models), logic (services), UI (cli)
- Each layer has single responsibility
- Easy to test layers independently

**Alternatives Considered**:
- **Single file**: Rejected - violates clean code principle (Principle III)
- **MVC pattern**: Rejected - overkill for console app, no "controller" needed
- **Layered with repository**: Rejected - no persistence in Phase I

**Rationale**: Three layers balance simplicity with clean separation of concerns

## Best Practices Identified

### Python 3.13+ Idioms

1. **Type Hints**: Use modern union syntax `Task | None` instead of `Optional[Task]`
2. **Dataclasses**: Prefer `@dataclass` for data containers
3. **Type Aliases**: Define complex types: `TaskDict = dict[int, Task]`
4. **F-strings**: Use for all string formatting
5. **List Comprehensions**: Use where readable, avoid complex nesting

### Console Application Patterns

1. **Menu Loop**: While True loop with break on exit
2. **Input Prompts**: Always provide clear prompts with examples
3. **Output Formatting**: Use consistent header/separator style
4. **Error Recovery**: Always return to safe state (main menu)
5. **Graceful Exit**: Handle Ctrl+C (KeyboardInterrupt)

### Clean Code Practices

1. **Single Responsibility**: Each function does one thing
2. **Small Functions**: Prefer 10-20 lines, max 50 lines
3. **Type Hints**: All function signatures typed
4. **Docstrings**: Required for public methods (not private)
5. **PEP 8**: 4-space indent, 79-char lines (relaxed to 100 for readability)

## Integration Patterns

### Service-CLI Integration

**Pattern**: Dependency Injection

```python
# CLI receives service instance in constructor
class CLI:
    def __init__(self, service: TaskService):
        self._service = service

    def handle_add_task(self):
        title = input("Title: ").strip()
        task = self._service.create_task(title)
        print(f"Task #{task.id} created")
```

**Why**: Loose coupling, easy to test, easy to swap implementations

### Error Communication

**Pattern**: Boolean returns for operations, None for not found

```python
def update_title(task_id: int, new_title: str) -> bool:
    """Returns True if updated, False if validation failed or not found"""
    if not new_title.strip():
        return False  # Validation failure
    if task_id not in self._tasks:
        return False  # Not found
    self._tasks[task_id].title = new_title
    return True
```

**Why**: Explicit success/failure, CLI decides error message presentation

## Performance Considerations

### Expected Performance Characteristics

- **Create Task**: O(1) - dictionary insert, counter increment
- **Get Task**: O(1) - dictionary lookup
- **List Tasks**: O(n) - convert dict.values() to list
- **Update Task**: O(1) - dictionary lookup + field assignment
- **Delete Task**: O(1) - dictionary delete

**Assessment**: All operations meet <1 second requirement (NFR-002) even with 10,000+ tasks

### Memory Usage

- **Task Object**: ~100 bytes per task (4 fields + Python overhead)
- **Dictionary**: ~50 bytes per entry overhead
- **Total**: ~150 bytes per task
- **10,000 tasks**: ~1.5 MB (negligible)

**Assessment**: Memory not a concern for in-memory Phase I scope

## Risks and Mitigations

### Risk 1: Very Long Titles/Descriptions

**Impact**: Poor console display, line wrapping
**Mitigation**: Accept all lengths per spec, truncate for list view, show full in detail view
**Status**: Acceptable - spec allows long inputs (Assumptions section)

### Risk 2: Keyboard Interrupt During Input

**Impact**: Unhandled exception, abrupt termination
**Mitigation**: Wrap main loop in try/except KeyboardInterrupt, display "Exiting..." message
**Status**: Planned for Phase 5 (Polish)

### Risk 3: Non-UTF-8 Characters in Task Data

**Impact**: Potential display issues on some terminals
**Mitigation**: Python 3 handles Unicode natively, assume UTF-8 terminal
**Status**: Low risk - Python 3 default is UTF-8

### Risk 4: Large ID Numbers (Edge Case)

**Impact**: Unlikely but possible in very long sessions
**Mitigation**: Not needed for Phase I (in-memory session scope), Python int is unbounded
**Status**: Deferred to future phases

## Summary

All technical unknowns resolved. Plan is feasible with:
- Python 3.13 standard library (no external dependencies)
- Dataclass for Task model
- Dictionary storage for O(1) operations
- Three-layer architecture for clean separation
- Two-layer validation for reusability
- Sequential integer IDs for user-friendliness

**Ready for Phase 1**: Data model and contracts design
