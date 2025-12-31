---
description: Execute common development commands for the todo-app project
---

## Available Development Commands

Run these commands in your terminal:

```bash
# Setup - Install dependencies
uv sync --extra dev

# Run the application
uv run python -m src

# Run tests
uv run pytest

# Run tests with coverage
uv run pytest --cov=src --cov-report=html

# Type checking
uv run mypy src/
```

## Quick Reference

| Command | Purpose |
|---------|---------|
| `uv sync --extra dev` | Install all dependencies including dev tools |
| `uv run python -m src` | Run the todo app |
| `uv run pytest` | Run test suite |
| `uv run pytest --cov=src --cov-report=html` | Run tests with HTML coverage report |
| `uv run mypy src/` | Type check the source code |
