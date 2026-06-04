import importlib

import pytest


@pytest.fixture
def core_with_temp_storage(tmp_path, monkeypatch):
    tasks_file = tmp_path / "tasks.json"
    log_file = tmp_path / "task_manager.log"
    monkeypatch.setenv("TASKS_FILE_PATH", str(tasks_file))
    monkeypatch.setenv("TASK_MANAGER_LOG_PATH", str(log_file))

    import task_manager.core as core

    return importlib.reload(core)


def test_add_task(core_with_temp_storage):
    core = core_with_temp_storage

    task = core.add_task("Write tests", "high")
    tasks = core.load_tasks()

    assert task["id"] == 1
    assert task["description"] == "Write tests"
    assert task["priority"] == "high"
    assert task["completed"] is False
    assert tasks == [task]


def test_add_task_rejects_empty_description(core_with_temp_storage):
    core = core_with_temp_storage

    with pytest.raises(ValueError, match="description cannot be empty"):
        core.add_task("   ")


def test_delete_task(core_with_temp_storage):
    core = core_with_temp_storage

    added = core.add_task("Delete me")
    deleted = core.delete_task(added["id"])

    assert deleted == added
    assert core.load_tasks() == []


def test_delete_unknown_task_raises_error(core_with_temp_storage):
    core = core_with_temp_storage

    with pytest.raises(ValueError, match="does not exist"):
        core.delete_task(999)
