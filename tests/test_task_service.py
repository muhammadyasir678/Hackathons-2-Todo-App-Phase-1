"""Tests for the TaskService."""

import pytest
from src.services.task_service import TaskService


class TestTaskService:
    """Test cases for the TaskService class."""

    def test_create_task(self):
        """Test creating a task returns task with unique ID."""
        service = TaskService()
        task = service.create_task("Buy milk")
        assert task.id == 1
        assert task.title == "Buy milk"
        assert task.status == "incomplete"

    def test_create_multiple_tasks_unique_ids(self):
        """Test creating multiple tasks assigns unique sequential IDs."""
        service = TaskService()
        task1 = service.create_task("Task 1")
        task2 = service.create_task("Task 2")
        task3 = service.create_task("Task 3")
        assert task1.id == 1
        assert task2.id == 2
        assert task3.id == 3

    def test_create_task_with_description(self):
        """Test creating task with description."""
        service = TaskService()
        task = service.create_task("Buy groceries", "Milk, eggs, bread")
        assert task.description == "Milk, eggs, bread"

    def test_create_task_strips_whitespace(self):
        """Test that title and description are stripped."""
        service = TaskService()
        task = service.create_task("  Title  ", "  Description  ")
        assert task.title == "Title"
        assert task.description == "Description"

    def test_create_task_empty_title_raises(self):
        """Test that empty title raises ValueError."""
        service = TaskService()
        with pytest.raises(ValueError, match="Title cannot be empty"):
            service.create_task("")

    def test_create_task_whitespace_title_raises(self):
        """Test that whitespace-only title raises ValueError."""
        service = TaskService()
        with pytest.raises(ValueError, match="Title cannot be empty"):
            service.create_task("   ")

    def test_get_task_exists(self):
        """Test retrieving an existing task."""
        service = TaskService()
        created = service.create_task("Test task")
        retrieved = service.get_task(created.id)
        assert retrieved == created

    def test_get_task_not_exists(self):
        """Test retrieving non-existent task returns None."""
        service = TaskService()
        result = service.get_task(999)
        assert result is None

    def test_list_tasks_empty(self):
        """Test listing tasks when empty."""
        service = TaskService()
        assert service.list_tasks() == []

    def test_list_tasks_multiple(self):
        """Test listing all tasks."""
        service = TaskService()
        service.create_task("Task 1")
        service.create_task("Task 2")
        service.create_task("Task 3")
        tasks = service.list_tasks()
        assert len(tasks) == 3

    def test_update_title(self):
        """Test updating task title."""
        service = TaskService()
        service.create_task("Old title")
        result = service.update_title(1, "New title")
        assert result is True
        task = service.get_task(1)
        assert task is not None
        assert task.title == "New title"

    def test_update_title_empty_fails(self):
        """Test that empty title update fails."""
        service = TaskService()
        service.create_task("Original")
        result = service.update_title(1, "")
        assert result is False
        task = service.get_task(1)
        assert task is not None
        assert task.title == "Original"

    def test_update_title_whitespace_fails(self):
        """Test that whitespace-only title update fails."""
        service = TaskService()
        service.create_task("Original")
        result = service.update_title(1, "   ")
        assert result is False

    def test_update_title_not_exists(self):
        """Test updating title of non-existent task."""
        service = TaskService()
        result = service.update_title(999, "New title")
        assert result is False

    def test_update_description(self):
        """Test updating task description."""
        service = TaskService()
        service.create_task("Task")
        result = service.update_description(1, "New description")
        assert result is True
        task = service.get_task(1)
        assert task is not None
        assert task.description == "New description"

    def test_update_description_empty(self):
        """Test updating description to empty string."""
        service = TaskService()
        service.create_task("Task", "Old desc")
        service.update_description(1, "")
        task = service.get_task(1)
        assert task is not None
        assert task.description == ""

    def test_update_description_not_exists(self):
        """Test updating description of non-existent task."""
        service = TaskService()
        result = service.update_description(999, "New")
        assert result is False

    def test_toggle_status_incomplete_to_complete(self):
        """Test toggling from incomplete to complete."""
        service = TaskService()
        service.create_task("Task")
        service.toggle_status(1)
        task = service.get_task(1)
        assert task is not None
        assert task.status == "complete"

    def test_toggle_status_complete_to_incomplete(self):
        """Test toggling from complete to incomplete."""
        service = TaskService()
        service.create_task("Task")
        service.toggle_status(1)
        service.toggle_status(1)
        task = service.get_task(1)
        assert task is not None
        assert task.status == "incomplete"

    def test_toggle_status_not_exists(self):
        """Test toggling non-existent task."""
        service = TaskService()
        result = service.toggle_status(999)
        assert result is False

    def test_delete_task(self):
        """Test deleting a task."""
        service = TaskService()
        service.create_task("Task")
        result = service.delete_task(1)
        assert result is True
        assert service.get_task(1) is None
        assert service.list_tasks() == []

    def test_delete_task_not_exists(self):
        """Test deleting non-existent task."""
        service = TaskService()
        result = service.delete_task(999)
        assert result is False

    def test_delete_task_preserves_others(self):
        """Test that deleting one task doesn't affect others."""
        service = TaskService()
        service.create_task("Task 1")
        service.create_task("Task 2")
        service.create_task("Task 3")
        service.delete_task(2)
        tasks = service.list_tasks()
        assert len(tasks) == 2
        assert service.get_task(1) is not None
        assert service.get_task(3) is not None
        assert service.get_task(2) is None
