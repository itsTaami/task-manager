"""Tests for CLI commands."""

import pytest
from click.testing import CliRunner

from task_manager.cli import cli
from task_manager.storage import TaskStorage


@pytest.fixture
def runner():
    """Create a Click CLI test runner."""
    return CliRunner()


def test_add_task_basic(runner):
    """Test adding a basic task."""
    with runner.isolated_filesystem():
        result = runner.invoke(cli, ["add", "Buy groceries"])

        assert result.exit_code == 0
        assert "Task 1 added: Buy groceries" in result.output

        # Verify task was saved
        storage = TaskStorage()
        tasks = storage.load_tasks()
        assert len(tasks) == 1
        assert tasks[0].title == "Buy groceries"
        assert tasks[0].id == 1


def test_add_task_with_description(runner):
    """Test adding a task with description."""
    with runner.isolated_filesystem():
        result = runner.invoke(cli, ["add", "Buy groceries", "--description", "Milk and eggs"])

        assert result.exit_code == 0
        assert "Task 1 added: Buy groceries" in result.output

        storage = TaskStorage()
        tasks = storage.load_tasks()
        assert tasks[0].description == "Milk and eggs"


def test_add_task_with_due_date(runner):
    """Test adding a task with due date."""
    with runner.isolated_filesystem():
        result = runner.invoke(cli, ["add", "Submit report", "--due", "2026-03-20"])

        assert result.exit_code == 0

        storage = TaskStorage()
        tasks = storage.load_tasks()
        assert tasks[0].due_date == "2026-03-20"


def test_add_task_with_priority(runner):
    """Test adding a task with priority."""
    with runner.isolated_filesystem():
        result = runner.invoke(cli, ["add", "Fix bug", "--priority", "high"])

        assert result.exit_code == 0

        storage = TaskStorage()
        tasks = storage.load_tasks()
        assert tasks[0].priority == "high"


def test_add_task_all_options(runner):
    """Test adding a task with all options."""
    with runner.isolated_filesystem():
        result = runner.invoke(
            cli,
            [
                "add",
                "Complete project",
                "-d", "Important milestone",
                "--due", "2026-04-01",
                "-p", "high"
            ]
        )

        assert result.exit_code == 0

        storage = TaskStorage()
        tasks = storage.load_tasks()
        task = tasks[0]
        assert task.title == "Complete project"
        assert task.description == "Important milestone"
        assert task.due_date == "2026-04-01"
        assert task.priority == "high"
        assert task.status == "todo"


def test_add_task_invalid_date(runner):
    """Test adding a task with invalid date format."""
    with runner.isolated_filesystem():
        result = runner.invoke(cli, ["add", "Task", "--due", "invalid-date"])

        assert result.exit_code != 0
        assert "Invalid date format" in result.output


def test_add_multiple_tasks(runner):
    """Test adding multiple tasks with auto-incrementing IDs."""
    with runner.isolated_filesystem():
        runner.invoke(cli, ["add", "Task 1"])
        runner.invoke(cli, ["add", "Task 2"])
        runner.invoke(cli, ["add", "Task 3"])

        storage = TaskStorage()
        tasks = storage.load_tasks()
        assert len(tasks) == 3
        assert tasks[0].id == 1
        assert tasks[1].id == 2
        assert tasks[2].id == 3
