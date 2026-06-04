import json
from pathlib import Path

from task_manager.config import get_tasks_file_path
from task_manager.logger import setup_logger

logger = setup_logger()


def load_tasks(tasks_file: str | Path | None = None) -> list[dict]:
    """Load tasks from JSON storage."""
    path = Path(tasks_file) if tasks_file is not None else get_tasks_file_path()

    if not path.exists():
        return []

    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        logger.warning("Invalid JSON found in %s. Starting with an empty task list.", path)
        return []

    if not isinstance(data, list):
        logger.warning("Unexpected task file format in %s. Starting empty.", path)
        return []

    return data


def save_tasks(tasks: list[dict], tasks_file: str | Path | None = None) -> None:
    """Persist tasks to JSON storage."""
    path = Path(tasks_file) if tasks_file is not None else get_tasks_file_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(tasks, indent=2), encoding="utf-8")


def get_next_task_id(tasks: list[dict]) -> int:
    """Return the next numeric task id."""
    if not tasks:
        return 1
    return max(int(task["id"]) for task in tasks) + 1


def add_task(description: str, priority: str = "normal") -> dict:
    """Add a task and return it."""
    if not description.strip():
        raise ValueError("Task description cannot be empty.")

    tasks = load_tasks()
    task = {
        "id": get_next_task_id(tasks),
        "description": description.strip(),
        "priority": priority,
        "completed": False,
    }
    tasks.append(task)
    save_tasks(tasks)
    logger.info("Added task %s: %s", task["id"], task["description"])
    return task


def list_tasks() -> list[dict]:
    """Return all tasks."""
    tasks = load_tasks()
    logger.info("Listed %s task(s)", len(tasks))
    return tasks


def delete_task(task_id: int) -> dict:
    """Delete a task by id and return the deleted task."""
    tasks = load_tasks()
    for task in tasks:
        if int(task["id"]) == int(task_id):
            tasks.remove(task)
            save_tasks(tasks)
            logger.info("Deleted task %s", task_id)
            return task

    logger.warning("Task %s not found for deletion", task_id)
    raise ValueError(f"Task with id {task_id} does not exist.")
