"""Tests for the CLI Formatter."""

import pytest
from src.models.task import Task
from src.cli.formatter import Formatter


class TestFormatter:
    """Test cases for the Formatter class."""

    def test_format_task_list_empty(self):
        """Test formatting empty task list."""
        result = Formatter.format_task_list([])
        assert "No tasks found" in result

    def test_format_task_list_single(self):
        """Test formatting single task."""
        task = Task(id=1, title="Test task", status="incomplete")
        result = Formatter.format_task_list([task])
        assert "1." in result
        assert "[ ]" in result
        assert "Test task" in result

    def test_format_task_list_complete(self):
        """Test formatting complete task shows checkmark."""
        task = Task(id=1, title="Done task", status="complete")
        result = Formatter.format_task_list([task])
        assert "[✓]" in result

    def test_format_task_list_multiple(self):
        """Test formatting multiple tasks."""
        tasks = [
            Task(id=1, title="Task 1", status="incomplete"),
            Task(id=2, title="Task 2", status="complete"),
        ]
        result = Formatter.format_task_list(tasks)
        assert "1." in result
        assert "2." in result
        assert "[ ]" in result
        assert "[✓]" in result

    def test_format_task_details_incomplete(self):
        """Test formatting incomplete task details."""
        task = Task(
            id=1,
            title="Buy groceries",
            description="Milk, eggs, bread",
            status="incomplete"
        )
        result = Formatter.format_task_details(task)
        assert "Task ID: 1" in result
        assert "Buy groceries" in result
        assert "Incomplete" in result
        assert "[ ]" in result
        assert "Milk, eggs, bread" in result

    def test_format_task_details_complete(self):
        """Test formatting complete task details."""
        task = Task(id=1, title="Done", status="complete")
        result = Formatter.format_task_details(task)
        assert "Complete" in result
        assert "[✓]" in result

    def test_format_task_details_no_description(self):
        """Test formatting task without description."""
        task = Task(id=1, title="No desc", description="")
        result = Formatter.format_task_details(task)
        assert "(none)" in result

    def test_format_error(self):
        """Test error message formatting."""
        result = Formatter.format_error("Something went wrong")
        assert "[ERROR] Something went wrong" in result

    def test_format_success(self):
        """Test success message formatting."""
        result = Formatter.format_success("Operation successful")
        assert "[OK] Operation successful" in result

    def test_wrap_text_short(self):
        """Test wrapping short text."""
        result = Formatter._wrap_text("Short text", indent=2)
        assert "Short text" in result

    def test_wrap_text_long(self):
        """Test wrapping long text."""
        long_text = "This is a very long description that should be wrapped to multiple lines for better readability in the terminal"
        result = Formatter._wrap_text(long_text, indent=2)
        lines = result.split("\n")
        # Each line should be within reasonable width
        for line in lines:
            assert len(line) <= 70  # Account for indent

    def test_wrap_text_empty(self):
        """Test wrapping empty text."""
        result = Formatter._wrap_text("")
        assert result.strip() == ""
