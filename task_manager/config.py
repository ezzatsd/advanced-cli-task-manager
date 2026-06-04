import os
from pathlib import Path


def get_tasks_file_path() -> Path:
    """Return the task storage path from the environment or the default file."""
    return Path(os.getenv("TASKS_FILE_PATH", "tasks.json"))


def get_log_file_path() -> Path:
    """Return the log file path from the environment or the default file."""
    return Path(os.getenv("TASK_MANAGER_LOG_PATH", "logs/task_manager.log"))
