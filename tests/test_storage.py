"""Tests for storage utilities."""

import json
import os
import tempfile
from pathlib import Path

import pytest

from task_manager.models import Task
from task_manager.storage import TaskStorage


@pytest.fixture
def temp_storage():
    """Create a temporary storage file for testing."""
    with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.json') as f:
        temp_path = f.name

    storage = TaskStorage(temp_path)
    yield storage

    # Cleanup
    if os.path.exists(temp_path):
        os.remove(temp_path)


def test_load_tasks_empty_file(temp_storage):
    """Test loading tasks from non-existent file."""
    tasks = temp_storage.load_tasks()
    assert tasks == []


def test_save_and_load_tasks(temp_storage):
    """Test saving and loading tasks."""
    tasks = [
        Task(id=1, title="Task 1", description="First task"),
        Task(id=2, title="Task 2", description="Second task", priority="high"),
    ]

    temp_storage.save_tasks(tasks)
    loaded_tasks = temp_storage.load_tasks()

    assert len(loaded_tasks) == 2
    assert loaded_tasks[0].id == 1
    assert loaded_tasks[0].title == "Task 1"
    assert loaded_tasks[1].id == 2
    assert loaded_tasks[1].priority == "high"


def test_get_next_id_empty(temp_storage):
    """Test getting next ID when no tasks exist."""
    next_id = temp_storage.get_next_id()
    assert next_id == 1


def test_get_next_id_with_tasks(temp_storage):
    """Test getting next ID with existing tasks."""
    tasks = [
        Task(id=1, title="Task 1"),
        Task(id=3, title="Task 3"),
        Task(id=2, title="Task 2"),
    ]
    temp_storage.save_tasks(tasks)

    next_id = temp_storage.get_next_id()
    assert next_id == 4


def test_add_task(temp_storage):
    """Test adding a new task."""
    task = Task(id=1, title="New task")
    temp_storage.add_task(task)

    tasks = temp_storage.load_tasks()
    assert len(tasks) == 1
    assert tasks[0].title == "New task"


def test_get_task_by_id(temp_storage):
    """Test retrieving a task by ID."""
    tasks = [
        Task(id=1, title="Task 1"),
        Task(id=2, title="Task 2"),
    ]
    temp_storage.save_tasks(tasks)

    task = temp_storage.get_task_by_id(2)
    assert task is not None
    assert task.title == "Task 2"


def test_get_task_by_id_not_found(temp_storage):
    """Test retrieving a non-existent task."""
    task = temp_storage.get_task_by_id(999)
    assert task is None


def test_update_task(temp_storage):
    """Test updating an existing task."""
    tasks = [Task(id=1, title="Old title")]
    temp_storage.save_tasks(tasks)

    updated_task = Task(id=1, title="New title", description="Updated")
    result = temp_storage.update_task(updated_task)

    assert result is True
    loaded_task = temp_storage.get_task_by_id(1)
    assert loaded_task.title == "New title"
    assert loaded_task.description == "Updated"


def test_update_task_not_found(temp_storage):
    """Test updating a non-existent task."""
    task = Task(id=999, title="Non-existent")
    result = temp_storage.update_task(task)
    assert result is False


def test_delete_task(temp_storage):
    """Test deleting a task."""
    tasks = [
        Task(id=1, title="Task 1"),
        Task(id=2, title="Task 2"),
    ]
    temp_storage.save_tasks(tasks)

    result = temp_storage.delete_task(1)
    assert result is True

    remaining_tasks = temp_storage.load_tasks()
    assert len(remaining_tasks) == 1
    assert remaining_tasks[0].id == 2


def test_delete_task_not_found(temp_storage):
    """Test deleting a non-existent task."""
    result = temp_storage.delete_task(999)
    assert result is False


def test_save_creates_directory(temp_storage):
    """Test that save_tasks creates parent directory if needed."""
    # Create a path with non-existent directory
    temp_dir = tempfile.mkdtemp()
    nested_path = Path(temp_dir) / "subdir" / "tasks.json"

    storage = TaskStorage(str(nested_path))
    tasks = [Task(id=1, title="Test")]
    storage.save_tasks(tasks)

    assert nested_path.exists()

    # Cleanup
    import shutil
    shutil.rmtree(temp_dir)


def test_load_tasks_invalid_json(temp_storage):
    """Test loading tasks from file with invalid JSON."""
    # Write invalid JSON to file
    with open(temp_storage.filepath, "w") as f:
        f.write("{ invalid json }")

    with pytest.raises(json.JSONDecodeError):
        temp_storage.load_tasks()


def test_load_tasks_missing_tasks_key(temp_storage):
    """Test loading tasks from file without tasks key."""
    # Write valid JSON without tasks key
    with open(temp_storage.filepath, "w") as f:
        json.dump({"other_key": "value"}, f)

    tasks = temp_storage.load_tasks()
    assert tasks == []


def test_load_tasks_malformed_task(temp_storage):
    """Test loading tasks with some malformed entries."""
    # Write JSON with one good task and one malformed task
    with open(temp_storage.filepath, "w") as f:
        json.dump({
            "tasks": [
                {"id": 1, "title": "Good task"},
                {"bad": "task"},  # Missing required fields
                {"id": 2, "title": "Another good task"}
            ]
        }, f)

    # Should load good tasks and skip bad ones
    tasks = temp_storage.load_tasks()
    assert len(tasks) == 2
    assert tasks[0].id == 1
    assert tasks[1].id == 2
