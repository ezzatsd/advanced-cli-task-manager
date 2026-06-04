import argparse

from task_manager.core import add_task, delete_task, list_tasks
from task_manager.logger import setup_logger

logger = setup_logger()


def print_tasks(tasks: list[dict]) -> None:
    """Print tasks in a readable format."""
    if not tasks:
        print("No tasks found.")
        return

    for task in tasks:
        print(
            f"[{task['id']}] {task['description']} "
            f"(priority={task['priority']}, completed={task['completed']})"
        )


def build_parser() -> argparse.ArgumentParser:
    """Build the command-line parser."""
    parser = argparse.ArgumentParser(description="CLI Task Manager")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    add_parser = subparsers.add_parser("add", help="Add a new task")
    add_parser.add_argument("description", help="Task description")
    add_parser.add_argument(
        "-p",
        "--priority",
        choices=["low", "normal", "high"],
        default="normal",
        help="Task priority",
    )

    subparsers.add_parser("list", help="List all tasks")

    delete_parser = subparsers.add_parser("delete", help="Delete a task")
    delete_parser.add_argument("task_id", type=int, help="Task id to delete")

    return parser


def main() -> None:
    """CLI entry point."""
    parser = build_parser()
    args = parser.parse_args()

    if args.command == "add":
        task = add_task(args.description, args.priority)
        print(f"Added task #{task['id']}: {task['description']}")
    elif args.command == "list":
        print_tasks(list_tasks())
    elif args.command == "delete":
        try:
            task = delete_task(args.task_id)
        except ValueError as error:
            parser.error(str(error))
        print(f"Deleted task #{task['id']}: {task['description']}")
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
