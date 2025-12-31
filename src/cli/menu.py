"""CLI Menu - Command-line interface for the Todo App."""

from src.services.task_service import TaskService
from src.cli.formatter import Formatter


class CLI:
    """Handles all CLI interactions for the Todo App."""

    def __init__(self, task_service: TaskService) -> None:
        """Initialize CLI with TaskService dependency.

        Args:
            task_service: TaskService instance for task operations
        """
        self._service = task_service

    def display_main_menu(self) -> None:
        """Display the main menu options."""
        print("\n" + "=" * 50)
        print("           TODO APP - Main Menu")
        print("=" * 50)
        print("  1. Add New Task")
        print("  2. View All Tasks")
        print("  3. View Task Details")
        print("  4. Toggle Task Complete/Incomplete")
        print("  5. Update Task")
        print("  6. Delete Task")
        print("  0. Exit")
        print("=" * 50)

    def _get_input(self, prompt: str) -> str:
        """Get user input with prompt.

        Args:
            prompt: Input prompt string

        Returns:
            User input string (stripped)
        """
        return input(prompt).strip()

    def _get_validated_choice(self) -> int:
        """Get and validate menu choice input.

        Returns:
            Valid menu choice (0-6)

        Raises:
            ValueError: If input is not a valid integer in range
        """
        while True:
            choice = self._get_input("Enter your choice (0-6): ")
            if not choice:
                print(Formatter.format_error("Please enter a number"))
                continue

            try:
                num = int(choice)
                if 0 <= num <= 6:
                    return num
                print(Formatter.format_error("Choice must be between 0 and 6"))
            except ValueError:
                print(Formatter.format_error("Please enter a valid number"))

    def _get_validated_task_id(self, prompt: str) -> int:
        """Get and validate task ID input.

        Args:
            prompt: Input prompt string

        Returns:
            Valid task ID

        Raises:
            ValueError: If input is not a valid task ID
        """
        while True:
            task_id_str = self._get_input(prompt)
            if not task_id_str:
                print(Formatter.format_error("Task ID is required"))
                continue

            try:
                task_id = int(task_id_str)
                if task_id <= 0:
                    print(Formatter.format_error("Task ID must be a positive number"))
                    continue

                if self._service.get_task(task_id) is None:
                    print(Formatter.format_error(f"Task with ID {task_id} does not exist"))
                    continue

                return task_id
            except ValueError:
                print(Formatter.format_error("Please enter a valid task ID number"))

    def _get_title(self) -> str:
        """Get and validate task title input.

        Returns:
            Valid task title

        Raises:
            ValueError: If title is empty or whitespace-only
        """
        while True:
            title = self._get_input("Task title: ").strip()
            if not title:
                print(Formatter.format_error("Title cannot be empty"))
                continue
            if not title or title.isspace():
                print(Formatter.format_error("Title cannot be whitespace-only"))
                continue
            return title

    def handle_add_task(self) -> None:
        """Handle adding a new task."""
        print("\n--- Add New Task ---")
        title = self._get_title()
        description = self._get_input("Description (optional): ").strip()

        task = self._service.create_task(title, description)
        print(Formatter.format_success(f"Task created successfully! (ID: {task.id})"))

    def handle_view_all(self) -> None:
        """Handle viewing all tasks."""
        tasks = self._service.list_tasks()
        print("\n" + Formatter.format_task_list(tasks))

    def handle_view_details(self) -> None:
        """Handle viewing details of a specific task."""
        print("\n--- View Task Details ---")
        task_id = self._get_validated_task_id("Enter task ID: ")

        task = self._service.get_task(task_id)
        if task:
            print(Formatter.format_task_details(task))
        else:
            print(Formatter.format_error(f"Task with ID {task_id} not found"))

    def handle_toggle_status(self) -> None:
        """Handle toggling task completion status."""
        print("\n--- Toggle Task Status ---")
        task_id = self._get_validated_task_id("Enter task ID: ")

        task = self._service.get_task(task_id)
        if task and self._service.toggle_status(task_id):
            status = "complete" if task.status == "complete" else "incomplete"
            print(Formatter.format_success(f"Task {task_id} marked as {status}"))
        else:
            print(Formatter.format_error(f"Failed to toggle task {task_id}"))

    def handle_update_task(self) -> None:
        """Handle updating task information."""
        print("\n--- Update Task ---")
        print("What would you like to update?")
        print("  1. Title")
        print("  2. Description")
        print("  0. Cancel")

        while True:
            choice = self._get_input("Enter choice: ").strip()
            if choice == "0":
                print("Update cancelled.")
                return

            if choice not in ("1", "2"):
                print(Formatter.format_error("Please enter 1, 2, or 0"))
                continue

            task_id = self._get_validated_task_id("Enter task ID: ")

            if choice == "1":
                new_title = self._get_title()
                if self._service.update_title(task_id, new_title):
                    print(Formatter.format_success(f"Task {task_id} title updated"))
                else:
                    print(Formatter.format_error(f"Failed to update task {task_id}"))
            else:
                new_description = self._get_input("New description: ").strip()
                if self._service.update_description(task_id, new_description):
                    print(Formatter.format_success(f"Task {task_id} description updated"))
                else:
                    print(Formatter.format_error(f"Failed to update task {task_id}"))

            return

    def handle_delete_task(self) -> None:
        """Handle deleting a task."""
        print("\n--- Delete Task ---")
        task_id = self._get_validated_task_id("Enter task ID: ")

        confirm = self._get_input(f"Delete task {task_id}? (y/n): ").strip().lower()
        if confirm == "y":
            if self._service.delete_task(task_id):
                print(Formatter.format_success(f"Task {task_id} deleted"))
            else:
                print(Formatter.format_error(f"Failed to delete task {task_id}"))
        else:
            print("Delete cancelled.")

    def run(self) -> None:
        """Run the main CLI loop."""
        while True:
            self.display_main_menu()
            try:
                choice = self._get_validated_choice()

                if choice == 0:
                    print("\nGoodbye!")
                    break
                elif choice == 1:
                    self.handle_add_task()
                elif choice == 2:
                    self.handle_view_all()
                elif choice == 3:
                    self.handle_view_details()
                elif choice == 4:
                    self.handle_toggle_status()
                elif choice == 5:
                    self.handle_update_task()
                elif choice == 6:
                    self.handle_delete_task()
            except KeyboardInterrupt:
                print("\n\nGoodbye!")
                break
