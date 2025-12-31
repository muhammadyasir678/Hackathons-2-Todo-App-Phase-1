# Todo App - Phase I

A console-based task management application built with Python 3.13+.

## Overview

Todo App Phase I is a menu-driven CLI application for managing tasks. It allows users to create, view, update, toggle, and delete tasks through a simple numbered menu interface.

### Core Features

| Feature | Description |
|---------|-------------|
| Add Tasks | Create tasks with title (required) and description (optional) |
| View Tasks | List all tasks with status indicators ([ ] incomplete, [✓] complete) |
| View Details | See full task information including description |
| Toggle Status | Mark tasks as complete/incomplete |
| Update Task | Edit task title or description |
| Delete Task | Remove tasks with confirmation |

### Project Highlights

- **Python 3.13+** - Modern Python with type hints
- **Menu-driven CLI** - Simple numbered menu navigation
- **In-memory storage** - Tasks persist during session only
- **PEP 8 compliant** - Clean, readable code
- **100% standard library** - No external dependencies

## Installation

```bash
# Create virtual environment
uv venv .venv

# Activate virtual environment
source .venv/bin/activate  # Linux/macOS
# or
.venv\Scripts\activate     # Windows

# Install dependencies
uv sync --extra dev
```

## Usage

```bash
# Run the application
todo

# Or using uv
uv run python -m src
```

## Development Commands

```bash
# Install all dependencies including dev tools
uv sync --extra dev

# Run the application
uv run python -m src

# Run test suite
uv run pytest

# Run tests with coverage (generates htmlcov/index.html)
uv run pytest --cov=src --cov-report=html

# Type check the source code
uv run mypy src/
```

### Quick Reference

| Command | Purpose |
|---------|---------|
| `uv sync --extra dev` | Install all dependencies including dev tools |
| `uv run python -m src` | Run the todo app |
| `uv run pytest` | Run test suite |
| `uv run pytest --cov=src --cov-report=html` | Run tests with HTML coverage report |
| `uv run mypy src/` | Type check the source code |

## Running Tests

```bash
# Run all tests with verbose output
pytest tests/ -v

# Run with coverage
pytest --cov=src
```

## Project Structure

```
todo-app/
├── src/
│   ├── __init__.py
│   ├── main.py              # Application entry point
│   ├── models/
│   │   ├── __init__.py
│   │   └── task.py          # Task data model
│   ├── services/
│   │   ├── __init__.py
│   │   └── task_service.py  # Business logic for tasks
│   └── cli/
│       ├── __init__.py
│       ├── formatter.py     # Output formatting
│       └── menu.py          # Menu-driven interface
├── tests/
│   ├── __init__.py
│   ├── test_task_model.py
│   ├── test_task_service.py
│   └── test_formatter.py
├── specs/
│   └── 001-todo-app-core/
│       ├── spec.md          # Feature specification
│       ├── plan.md          # Architecture decisions
│       ├── tasks.md         # Implementation tasks
│       └── contracts/       # API contracts
├── history/
│   ├── prompts/             # Prompt History Records
│   └── adr/                 # Architecture Decision Records
├── .claude/
│   └── commands/
│       └── dev.md           # Development commands
├── pyproject.toml
└── README.md
```

## Architecture

This project follows Spec-Driven Development (SDD) methodology:

1. **spec.md** - User stories, requirements, and acceptance criteria
2. **plan.md** - Architectural decisions and trade-offs
3. **tasks.md** - Actionable implementation tasks
4. **contracts/** - API and interface specifications

## License

MIT
