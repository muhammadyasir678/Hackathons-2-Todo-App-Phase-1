"""Task data model for the Todo App."""

from dataclasses import dataclass


@dataclass
class Task:
    """Represents a single todo item.

    Attributes:
        id: Unique identifier (assigned by service, immutable after creation)
        title: Short task description (required, user-provided, mutable)
        description: Detailed task information (optional, user-provided, mutable)
        status: Completion state - "complete" or "incomplete" (mutable)
    """
    id: int
    title: str
    description: str = ""
    status: str = "incomplete"

    def __repr__(self) -> str:
        """Readable representation for debugging."""
        status_icon = "[✓]" if self.status == "complete" else "[ ]"
        return f"Task({self.id}, {status_icon}, {self.title!r})"
