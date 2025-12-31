"""Formatter - Output formatting utilities for the Todo App CLI."""

from src.models.task import Task


class Formatter:
    """Handles all output formatting for consistent CLI display."""

    @staticmethod
    def format_task_list(tasks: list[Task]) -> str:
        """Format a list of tasks for compact display.

        Args:
            tasks: List of Task objects to display

        Returns:
            Formatted string representation of task list
        """
        if not tasks:
            return "No tasks found. Add a task to get started!"

        lines = ["-" * 50, "Tasks:", "-" * 50]
        for task in tasks:
            status_icon = "[✓]" if task.status == "complete" else "[ ]"
            lines.append(f"  {task.id}. {status_icon} {task.title}")
        lines.append("-" * 50)

        return "\n".join(lines)

    @staticmethod
    def format_task_details(task: Task) -> str:
        """Format a single task for detailed display.

        Args:
            task: Task object to display

        Returns:
            Formatted string with full task details
        """
        status_text = "Complete" if task.status == "complete" else "Incomplete"
        status_icon = "[✓]" if task.status == "complete" else "[ ]"

        lines = [
            "=" * 50,
            f"Task ID: {task.id}",
            "=" * 50,
            f"Title:    {task.title}",
            f"Status:   {status_icon} {status_text}",
            "-" * 50,
        ]

        if task.description:
            lines.extend([
                "Description:",
                Formatter._wrap_text(task.description, indent=2),
            ])
        else:
            lines.append("Description: (none)")

        lines.append("=" * 50)

        return "\n".join(lines)

    @staticmethod
    def format_error(message: str) -> str:
        """Format an error message for display.

        Args:
            message: Error message to display

        Returns:
            Formatted error string
        """
        return f"[ERROR] {message}"

    @staticmethod
    def format_success(message: str) -> str:
        """Format a success message for display.

        Args:
            message: Success message to display

        Returns:
            Formatted success string
        """
        return f"[OK] {message}"

    @staticmethod
    def _wrap_text(text: str, indent: int = 0) -> str:
        """Wrap text to fit within reasonable line width.

        Args:
            text: Text to wrap
            indent: Number of spaces to indent each line

        Returns:
            Wrapped text with proper indentation
        """
        max_width = 60
        indent_str = " " * indent
        lines = []
        words = text.split()

        if not words:
            return indent_str

        current_line = indent_str
        for word in words:
            if len(current_line) + len(word) + 1 <= max_width:
                current_line += (" " if current_line != indent_str else "") + word
            else:
                lines.append(current_line)
                current_line = indent_str + word

        lines.append(current_line)
        return "\n".join(lines)
