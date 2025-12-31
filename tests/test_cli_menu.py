"""Tests for the CLI Menu handlers."""

import pytest
from io import StringIO
from unittest.mock import patch

from src.services.task_service import TaskService
from src.cli.menu import CLI
from src.cli.formatter import Formatter


class TestCLIMenu:
    """Test cases for the CLI Menu class."""

    @pytest.fixture
    def service(self):
        """Create a fresh TaskService for each test."""
        return TaskService()

    @pytest.fixture
    def cli(self, service):
        """Create a CLI instance with the service."""
        return CLI(service)

    def test_cli_initialization(self, cli, service):
        """Test CLI is initialized with TaskService."""
        assert cli._service is service

    def test_display_main_menu(self, cli):
        """Test main menu display."""
        with patch("sys.stdout", new_callable=StringIO) as mock_stdout:
            cli.display_main_menu()
            output = mock_stdout.getvalue()
            assert "TODO APP - Main Menu" in output
            assert "1. Add New Task" in output
            assert "0. Exit" in output

    def test_get_input(self, cli):
        """Test user input retrieval."""
        with patch("builtins.input", return_value="  test input  "):
            result = cli._get_input("Prompt: ")
        assert result == "test input"

    def test_get_validated_choice_valid(self, cli):
        """Test valid choice input."""
        with patch("builtins.input", return_value="2"):
            result = cli._get_validated_choice()
        assert result == 2

    def test_get_validated_choice_invalid_non_numeric(self, cli):
        """Test invalid non-numeric choice."""
        with patch("builtins.input", side_effect=["abc", "2"]):
            with patch("sys.stdout", new_callable=StringIO) as mock_stdout:
                result = cli._get_validated_choice()
                output = mock_stdout.getvalue()
                assert "Please enter a valid number" in output
                assert result == 2

    def test_get_validated_choice_out_of_range(self, cli):
        """Test choice out of valid range."""
        with patch("builtins.input", side_effect=["7", "2"]):
            with patch("sys.stdout", new_callable=StringIO) as mock_stdout:
                result = cli._get_validated_choice()
                output = mock_stdout.getvalue()
                assert "Choice must be between 0 and 6" in output
                assert result == 2

    def test_get_validated_choice_empty(self, cli):
        """Test empty choice input."""
        with patch("builtins.input", side_effect=["", "2"]):
            with patch("sys.stdout", new_callable=StringIO) as mock_stdout:
                result = cli._get_validated_choice()
                output = mock_stdout.getvalue()
                assert "Please enter a number" in output
                assert result == 2

    def test_get_validated_task_id_valid(self, cli, service):
        """Test valid task ID input."""
        service.create_task("Test task")
        with patch("builtins.input", return_value="1"):
            result = cli._get_validated_task_id("Enter ID: ")
        assert result == 1

    def test_get_validated_task_id_not_exists(self, cli, service):
        """Test non-existent task ID."""
        with patch("builtins.input", side_effect=["999", "1"]):
            with patch("sys.stdout", new_callable=StringIO) as mock_stdout:
                service.create_task("Test task")
                result = cli._get_validated_task_id("Enter ID: ")
                output = mock_stdout.getvalue()
                assert "does not exist" in output
                assert result == 1

    def test_get_validated_task_id_invalid(self, cli):
        """Test invalid task ID format."""
        with patch("builtins.input", side_effect=["abc", "1"]):
            with patch("sys.stdout", new_callable=StringIO) as mock_stdout:
                service = TaskService()
                service.create_task("Test task")
                cli = CLI(service)
                result = cli._get_validated_task_id("Enter ID: ")
                output = mock_stdout.getvalue()
                assert "valid task ID number" in output
                assert result == 1

    def test_get_title_valid(self, cli):
        """Test valid title input."""
        with patch("builtins.input", return_value="  My Task  "):
            result = cli._get_title()
        assert result == "My Task"

    def test_get_title_empty(self, cli):
        """Test empty title input."""
        with patch("builtins.input", side_effect=["", "Valid Title"]):
            with patch("sys.stdout", new_callable=StringIO) as mock_stdout:
                result = cli._get_title()
                output = mock_stdout.getvalue()
                assert "Title cannot be empty" in output
                assert result == "Valid Title"

    def test_get_title_whitespace(self, cli):
        """Test whitespace-only title input."""
        with patch("builtins.input", side_effect=["   ", "Valid Title"]):
            with patch("sys.stdout", new_callable=StringIO) as mock_stdout:
                result = cli._get_title()
                output = mock_stdout.getvalue()
                assert "whitespace-only" in output
                assert result == "Valid Title"

    def test_handle_add_task(self, cli, service):
        """Test adding a task via CLI."""
        with patch("builtins.input", side_effect=["Task Title", "Task Description"]):
            with patch("sys.stdout", new_callable=StringIO) as mock_stdout:
                cli.handle_add_task()
                output = mock_stdout.getvalue()
                assert "Task created successfully" in output
                assert service.list_tasks()[0].title == "Task Title"
                assert service.list_tasks()[0].description == "Task Description"

    def test_handle_add_task_without_description(self, cli, service):
        """Test adding task without description."""
        with patch("builtins.input", return_value=""):
            cli.handle_add_task()
        assert len(service.list_tasks()) == 1
        assert service.list_tasks()[0].description == ""

    def test_handle_view_all_empty(self, cli):
        """Test viewing all tasks when empty."""
        with patch("sys.stdout", new_callable=StringIO) as mock_stdout:
            cli.handle_view_all()
            output = mock_stdout.getvalue()
            assert "No tasks found" in output

    def test_handle_view_all_with_tasks(self, cli, service):
        """Test viewing all tasks with content."""
        service.create_task("Task 1")
        service.create_task("Task 2")
        with patch("sys.stdout", new_callable=StringIO) as mock_stdout:
            cli.handle_view_all()
            output = mock_stdout.getvalue()
            assert "Task 1" in output
            assert "Task 2" in output

    def test_handle_view_details(self, cli, service):
        """Test viewing task details."""
        service.create_task("Test Task", "My description")
        with patch("builtins.input", return_value="1"):
            with patch("sys.stdout", new_callable=StringIO) as mock_stdout:
                cli.handle_view_details()
                output = mock_stdout.getvalue()
                assert "Test Task" in output
                assert "My description" in output

    def test_handle_toggle_status(self, cli, service):
        """Test toggling task status."""
        service.create_task("Task")
        with patch("builtins.input", return_value="1"):
            with patch("sys.stdout", new_callable=StringIO) as mock_stdout:
                cli.handle_toggle_status()
                output = mock_stdout.getvalue()
                assert "marked as complete" in output
                assert service.get_task(1).status == "complete"

    def test_handle_update_task_title(self, cli, service):
        """Test updating task title."""
        service.create_task("Original")
        with patch("builtins.input", side_effect=["1", "1", "New Title"]):
            with patch("sys.stdout", new_callable=StringIO) as mock_stdout:
                cli.handle_update_task()
                output = mock_stdout.getvalue()
                assert "title updated" in output
                assert service.get_task(1).title == "New Title"

    def test_handle_update_task_description(self, cli, service):
        """Test updating task description."""
        service.create_task("Task")
        with patch("builtins.input", side_effect=["2", "1", "New Description"]):
            with patch("sys.stdout", new_callable=StringIO) as mock_stdout:
                cli.handle_update_task()
                output = mock_stdout.getvalue()
                assert "description updated" in output
                assert service.get_task(1).description == "New Description"

    def test_handle_update_task_cancel(self, cli, service):
        """Test cancelling update."""
        service.create_task("Task")
        with patch("builtins.input", return_value="0"):
            with patch("sys.stdout", new_callable=StringIO) as mock_stdout:
                cli.handle_update_task()
                output = mock_stdout.getvalue()
                assert "cancelled" in output

    def test_handle_delete_task_confirm_yes(self, cli, service):
        """Test deleting task with confirmation."""
        service.create_task("Task to delete")
        with patch("builtins.input", side_effect=["y"]):
            with patch("sys.stdout", new_callable=StringIO) as mock_stdout:
                with patch("builtins.input", return_value="1"):
                    cli.handle_delete_task()
                    output = mock_stdout.getvalue()
                    assert "deleted" in output
                    assert service.get_task(1) is None

    def test_handle_delete_task_confirm_no(self, cli, service):
        """Test cancelling delete."""
        service.create_task("Task to keep")
        with patch("builtins.input", side_effect=["n"]):
            with patch("sys.stdout", new_callable=StringIO):
                with patch("builtins.input", return_value="1"):
                    cli.handle_delete_task()
                    assert service.get_task(1) is not None
