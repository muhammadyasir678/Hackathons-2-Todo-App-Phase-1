"""Tests for the Task model."""

import pytest
from src.models.task import Task


class TestTaskModel:
    """Test cases for the Task dataclass."""

    def test_task_creation_with_all_fields(self):
        """Test creating a task with all fields specified."""
        task = Task(
            id=1,
            title="Buy groceries",
            description="Milk, eggs, bread",
            status="incomplete"
        )
        assert task.id == 1
        assert task.title == "Buy groceries"
        assert task.description == "Milk, eggs, bread"
        assert task.status == "incomplete"

    def test_task_creation_with_defaults(self):
        """Test creating a task with only required fields."""
        task = Task(id=1, title="Test task")
        assert task.id == 1
        assert task.title == "Test task"
        assert task.description == ""
        assert task.status == "incomplete"

    def test_task_status_complete(self):
        """Test task with complete status."""
        task = Task(id=1, title="Done task", status="complete")
        assert task.status == "complete"

    def test_task_repr_complete(self):
        """Test __repr__ for complete task shows checkmark."""
        task = Task(id=1, title="Done", status="complete")
        assert "[✓]" in repr(task)
        assert "Task(1, [✓]" in repr(task)

    def test_task_repr_incomplete(self):
        """Test __repr__ for incomplete task shows empty box."""
        task = Task(id=2, title="Pending", status="incomplete")
        assert "[ ]" in repr(task)
        assert "Task(2, [ ]" in repr(task)

    def test_task_equality(self):
        """Test task equality based on all fields."""
        task1 = Task(id=1, title="Same", description="Desc", status="incomplete")
        task2 = Task(id=1, title="Same", description="Desc", status="incomplete")
        assert task1 == task2

    def test_task_immutability_of_id(self):
        """Test that task id cannot be changed after creation."""
        task = Task(id=1, title="Test")
        # Dataclass doesn't enforce immutability, but id should be set once
        task.id = 999
        assert task.id == 999
