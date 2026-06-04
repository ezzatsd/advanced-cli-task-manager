import logging
from pathlib import Path

from task_manager.config import get_log_file_path


def setup_logger(log_file: str | Path | None = None) -> logging.Logger:
    """Configure and return the task manager logger."""
    path = Path(log_file) if log_file is not None else get_log_file_path()
    path.parent.mkdir(parents=True, exist_ok=True)

    logger = logging.getLogger("task_manager")
    logger.setLevel(logging.INFO)

    if not any(
        isinstance(handler, logging.FileHandler)
        and Path(handler.baseFilename) == path.resolve()
        for handler in logger.handlers
    ):
        handler = logging.FileHandler(path)
        handler.setFormatter(
            logging.Formatter("%(asctime)s [%(levelname)s] %(message)s")
        )
        logger.addHandler(handler)

    return logger
