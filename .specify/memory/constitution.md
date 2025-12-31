<!--
Sync Impact Report:
Version: 0.0.0 → 1.0.0 (initial ratification)
Changes:
  - Initial constitution created for Todo App Phase I
  - Six core principles established: Console-First Architecture, In-Memory Storage, Clean Code Standards, Test-Driven Development, Pythonic Best Practices, Spec-Driven Workflow
  - Development workflow and governance sections defined
  - All placeholders resolved
Templates requiring updates:
  ✅ plan-template.md - Constitution Check section already generic
  ✅ spec-template.md - Requirements align with principles
  ✅ tasks-template.md - Task structure supports console app testing
Follow-up TODOs: None
-->

# Todo App – Phase I Constitution

## Core Principles

### I. Console-First Architecture

The Todo App is a console-based application only. All user interaction occurs via text-based command line interface. No GUI, web interface, or API endpoints are permitted in Phase I.

**Rationale**: Focuses development on core business logic and data structures without the complexity of external interfaces. Console interaction provides immediate testability and clear input/output contracts.

### II. In-Memory Storage

All data MUST be stored in Python data structures (lists, dictionaries, objects) during runtime. No file persistence, no databases, no external storage of any kind is permitted.

**Rationale**: Phase I is strictly about building clean, working logic. Persistence adds complexity that belongs in later phases. In-memory forces clarity around data structures and state management.

### III. Clean Code Standards

Code MUST follow single responsibility principle. Each function/class has one clear purpose. Modules are organized by responsibility (models, services, UI). No "god objects" or multi-thousand-line files.

**Rationale**: Clean architecture enables testing, understanding, and future extension. Complexity must be earned through necessity, not introduced preemptively.

### IV. Test-Driven Development

Every feature MUST be testable via console interaction. Acceptance criteria MUST be verifiable by running the application and following documented steps. Automated tests are encouraged but not mandatory for Phase I.

**Rationale**: Console testability ensures features actually work for users. If you can't demonstrate it working in the console, it's not done.

### V. Pythonic Best Practices

Code MUST use Python 3.13+ features appropriately. Follow PEP 8 style guidelines. Use type hints where they clarify intent. Leverage standard library before adding dependencies. Prefer readability over cleverness.

**Rationale**: Python has established conventions that make code predictable and maintainable. Following the language's idioms reduces cognitive load.

### VI. Spec-Driven Workflow

No code may be written without a corresponding specification. The workflow is: spec → plan → tasks → implement. Features not in specs are out of scope and MUST be refused.

**Rationale**: Specifications prevent scope creep and ensure intentional design. Every line of code should trace back to a documented requirement.

## Technical Constraints

**Language**: Python 3.13 or higher (REQUIRED)

**Platform**: Any OS with Python 3.13+ (Linux, macOS, Windows via WSL)

**Architecture**: Single project structure under `/src` directory

**Dependencies**: Standard library preferred; external dependencies require justification

**Storage**: In-memory data structures only (lists, dicts, custom classes)

**State Management**: All state exists during program execution; restarting clears all data

**Unique Identifiers**: Tasks MUST have unique IDs (integer or UUID)

**Status Model**: Tasks have two states: complete or incomplete

**No Persistence**: File I/O, databases, or external storage systems are FORBIDDEN in Phase I

## Development Workflow

**Specification First**: All work begins with `/sp.specify` to create or update `specs/<feature>/spec.md`

**Planning**: After specification approval, run `/sp.plan` to create architecture and design documents

**Task Breakdown**: Run `/sp.tasks` to generate dependency-ordered implementation tasks

**Implementation**: Execute tasks via `/sp.implement` or manually, following the generated task list

**Validation**: Test each feature via console interaction against acceptance criteria

**Documentation**: Every feature requires updated specs; README.md and CLAUDE.md are mandatory deliverables

**Prompt History**: Record all significant interactions in `history/prompts/` via PHR workflow

**Architectural Decisions**: Significant design choices require ADR documentation in `history/adr/`

**Version Control**: Commit incrementally; each task or logical group gets its own commit

**Refusal Protocol**: If a request conflicts with spec or constitution, explain why and refuse implementation

## Governance

This constitution supersedes all other guidance. Any violation MUST be explicitly justified in planning documents under "Complexity Tracking" section.

**Amendment Process**:
- Amendments require user consent and documentation
- Version number MUST increment per semantic versioning (MAJOR.MINOR.PATCH)
- MAJOR: Backward-incompatible principle changes or removals
- MINOR: New principles or materially expanded guidance
- PATCH: Clarifications, wording fixes, non-semantic refinements
- All amendments MUST include migration plan for affected artifacts

**Compliance Review**:
- All PRs/reviews verify constitutional compliance
- Constitution Check in plan-template.md gates feature design
- Unjustified complexity is grounds for rejection
- Specs, plans, and tasks MUST align with principles

**Authority**:
- CLAUDE.md provides runtime agent guidance
- This constitution defines non-negotiable project rules
- Conflicts are resolved by explicit user decision

**Version**: 1.0.0 | **Ratified**: 2025-12-30 | **Last Amended**: 2025-12-30
