"""Tests for Task dataclass."""

from datetime import datetime
from task_manager.models import Task


def test_task_creation():
    """Test basic task creation."""
    task = Task(id=1, title="Test task")
    assert task.id == 1
    assert task.title == "Test task"
    assert task.status == "todo"
    assert task.priority == "medium"
    assert task.description == ""


def test_task_with_all_fields():
    """Test task creation with all fields."""
    task = Task(
        id=1,
        title="Buy groceries",
        description="Milk, eggs, bread",
        due_date="2026-02-15",
        priority="high",
        status="todo",
    )
    assert task.id == 1
    assert task.title == "Buy groceries"
    assert task.description == "Milk, eggs, bread"
    assert task.due_date == "2026-02-15"
    assert task.priority == "high"
    assert task.status == "todo"


def test_task_to_dict():
    """Test converting task to dictionary."""
    task = Task(
        id=1,
        title="Test task",
        description="Test description",
        due_date="2026-02-15",
        priority="high",
    )
    task_dict = task.to_dict()

    assert task_dict["id"] == 1
    assert task_dict["title"] == "Test task"
    assert task_dict["description"] == "Test description"
    assert task_dict["due_date"] == "2026-02-15"
    assert task_dict["priority"] == "high"
    assert task_dict["status"] == "todo"
    assert "created_at" in task_dict
    assert "updated_at" in task_dict


def test_task_from_dict():
    """Test creating task from dictionary."""
    data = {
        "id": 1,
        "title": "Test task",
        "description": "Test description",
        "due_date": "2026-02-15",
        "priority": "high",
        "status": "todo",
        "created_at": "2026-02-10T10:00:00",
        "updated_at": "2026-02-10T10:00:00",
    }
    task = Task.from_dict(data)

    assert task.id == 1
    assert task.title == "Test task"
    assert task.description == "Test description"
    assert task.due_date == "2026-02-15"
    assert task.priority == "high"
    assert task.status == "todo"
    assert task.created_at == "2026-02-10T10:00:00"
    assert task.updated_at == "2026-02-10T10:00:00"


def test_task_from_dict_with_defaults():
    """Test creating task from dictionary with missing optional fields."""
    data = {
        "id": 1,
        "title": "Test task",
    }
    task = Task.from_dict(data)

    assert task.id == 1
    assert task.title == "Test task"
    assert task.description == ""
    assert task.due_date == ""
    assert task.priority == "medium"
    assert task.status == "todo"


def test_task_timestamps():
    """Test that timestamps are set automatically."""
    task = Task(id=1, title="Test task")

    # Timestamps should be set
    assert task.created_at != ""
    assert task.updated_at != ""

    # Timestamps should be valid ISO format
    datetime.fromisoformat(task.created_at)
    datetime.fromisoformat(task.updated_at)
