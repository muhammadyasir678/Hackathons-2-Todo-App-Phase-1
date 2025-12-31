"""Todo App - Console-based task management application."""

from src.services.task_service import TaskService
from src.cli.menu import CLI


def main() -> None:
    """Main entry point for the Todo application."""
    print("Todo App initialized")
    service = TaskService()
    cli = CLI(service)
    cli.run()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nGoodbye!")
