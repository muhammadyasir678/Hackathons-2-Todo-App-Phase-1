"""TaskService - Business logic for task management."""

from src.models.task import Task


class TaskService:
    """Manages task lifecycle and business logic."""

    def __init__(self) -> None:
        """Initialize the task service with empty storage."""
        self._tasks: dict[int, Task] = {}
        self._next_id: int = 1

    def create_task(self, title: str, description: str = "") -> Task:
        """Create a new task with a unique ID.

        Args:
            title: The task title (required, must not be empty/whitespace-only)
            description: Optional detailed description

        Returns:
            The created Task object

        Raises:
            ValueError: If title is empty or whitespace-only
        """
        title = title.strip()
        if not title:
            raise ValueError("Title cannot be empty")

        task_id = self._next_id
        self._next_id += 1

        task = Task(
            id=task_id,
            title=title,
            description=description.strip() if description else "",
            status="incomplete"
        )
        self._tasks[task_id] = task
        return task

    def get_task(self, task_id: int) -> Task | None:
        """Retrieve a task by ID.

        Args:
            task_id: The unique task identifier

        Returns:
            Task if found, None otherwise
        """
        return self._tasks.get(task_id)

    def list_tasks(self) -> list[Task]:
        """Retrieve all tasks as a list.

        Returns:
            List of all tasks ordered by ID
        """
        return list(self._tasks.values())

    def update_title(self, task_id: int, new_title: str) -> bool:
        """Update a task's title.

        Args:
            task_id: The unique task identifier
            new_title: The new title (must not be empty/whitespace-only)

        Returns:
            True if updated, False if validation failed or task not found
        """
        new_title = new_title.strip()
        if not new_title:
            return False

        if task_id not in self._tasks:
            return False

        self._tasks[task_id].title = new_title
        return True

    def update_description(self, task_id: int, new_description: str) -> bool:
        """Update a task's description.

        Args:
            task_id: The unique task identifier
            new_description: The new description (can be empty)

        Returns:
            True if updated, False if task not found
        """
        if task_id not in self._tasks:
            return False

        self._tasks[task_id].description = new_description.strip() if new_description else ""
        return True

    def toggle_status(self, task_id: int) -> bool:
        """Toggle task status between complete and incomplete.

        Args:
            task_id: The unique task identifier

        Returns:
            True if toggled, False if task not found
        """
        if task_id not in self._tasks:
            return False

        current_status = self._tasks[task_id].status
        self._tasks[task_id].status = "complete" if current_status == "incomplete" else "incomplete"
        return True

    def delete_task(self, task_id: int) -> bool:
        """Delete a task permanently.

        Args:
            task_id: The unique task identifier

        Returns:
            True if deleted, False if task not found
        """
        if task_id not in self._tasks:
            return False

        del self._tasks[task_id]
        return True
