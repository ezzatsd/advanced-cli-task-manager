# Advanced CLI Task Manager

Advanced Python CLI exercise using `argparse`, JSON storage, environment variables, logging, and unit tests.

## Features

- Add tasks
- List tasks
- Delete tasks
- Store tasks in JSON
- Configure the storage file with `TASKS_FILE_PATH`
- Log actions to `logs/task_manager.log`
- Unit tests for `add_task()` and `delete_task()`

## Project Structure

```text
advanced_cli_task_manager/
├── task_manager/
│   ├── __init__.py
│   ├── cli.py
│   ├── core.py
│   ├── logger.py
│   └── config.py
├── tests/
│   └── test_core.py
├── tasks.json
├── requirements.txt
└── README.md
```

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Usage

Run from the project root:

```bash
python -m task_manager.cli add "Prepare DevOps lab" --priority high
python -m task_manager.cli list
python -m task_manager.cli delete 1
```

Use a custom task file:

```bash
export TASKS_FILE_PATH="/tmp/tasks.json"
python -m task_manager.cli add "Task stored in /tmp"
```

## Tests

```bash
pytest -v
```

## GitHub Submission

Create a public GitHub repository and push this folder as the project root.
