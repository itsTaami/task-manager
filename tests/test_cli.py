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


def test_list_tasks_empty(runner):
    """Test listing tasks when none exist."""
    with runner.isolated_filesystem():
        result = runner.invoke(cli, ["list"])

        assert result.exit_code == 0
        assert "No tasks found" in result.output


def test_list_tasks_basic(runner):
    """Test listing tasks."""
    with runner.isolated_filesystem():
        runner.invoke(cli, ["add", "Task 1"])
        runner.invoke(cli, ["add", "Task 2", "-p", "high"])

        result = runner.invoke(cli, ["list"])

        assert result.exit_code == 0
        assert "Task 1" in result.output
        assert "Task 2" in result.output
        assert "[HIGH]" in result.output
        assert "[MEDIUM]" in result.output


def test_list_tasks_with_description(runner):
    """Test listing tasks shows descriptions."""
    with runner.isolated_filesystem():
        runner.invoke(cli, ["add", "Task 1", "-d", "Important task"])

        result = runner.invoke(cli, ["list"])

        assert result.exit_code == 0
        assert "Task 1" in result.output
        assert "Important task" in result.output


def test_list_tasks_with_due_date(runner):
    """Test listing tasks shows due dates."""
    with runner.isolated_filesystem():
        runner.invoke(cli, ["add", "Task 1", "--due", "2026-03-20"])

        result = runner.invoke(cli, ["list"])

        assert result.exit_code == 0
        assert "due: 2026-03-20" in result.output


def test_list_tasks_filter_by_status(runner):
    """Test filtering tasks by status."""
    with runner.isolated_filesystem():
        # Add tasks and mark one as done
        runner.invoke(cli, ["add", "Todo task"])
        runner.invoke(cli, ["add", "Done task"])

        # Manually mark second task as done
        storage = TaskStorage()
        tasks = storage.load_tasks()
        tasks[1].status = "done"
        storage.save_tasks(tasks)

        # Test filtering
        result = runner.invoke(cli, ["list", "--status", "todo"])
        assert "Todo task" in result.output
        assert "Done task" not in result.output

        result = runner.invoke(cli, ["list", "--status", "done"])
        assert "Done task" in result.output
        assert "Todo task" not in result.output


def test_list_tasks_filter_by_priority(runner):
    """Test filtering tasks by priority."""
    with runner.isolated_filesystem():
        runner.invoke(cli, ["add", "Low priority", "-p", "low"])
        runner.invoke(cli, ["add", "High priority", "-p", "high"])

        result = runner.invoke(cli, ["list", "--priority", "high"])

        assert result.exit_code == 0
        assert "High priority" in result.output
        assert "Low priority" not in result.output


def test_done_task(runner):
    """Test marking a task as done."""
    with runner.isolated_filesystem():
        runner.invoke(cli, ["add", "Task to complete"])

        result = runner.invoke(cli, ["done", "1"])

        assert result.exit_code == 0
        assert "Task 1 marked as done" in result.output

        # Verify task status changed
        storage = TaskStorage()
        task = storage.get_task_by_id(1)
        assert task.status == "done"


def test_done_task_not_found(runner):
    """Test marking a non-existent task as done."""
    with runner.isolated_filesystem():
        result = runner.invoke(cli, ["done", "999"])

        assert result.exit_code != 0
        assert "Task 999 not found" in result.output


def test_done_task_updates_timestamp(runner):
    """Test that marking task as done updates the timestamp."""
    with runner.isolated_filesystem():
        runner.invoke(cli, ["add", "Task"])

        storage = TaskStorage()
        task_before = storage.get_task_by_id(1)
        original_updated_at = task_before.updated_at

        # Small delay to ensure timestamp changes
        import time
        time.sleep(0.01)

        runner.invoke(cli, ["done", "1"])

        task_after = storage.get_task_by_id(1)
        assert task_after.updated_at != original_updated_at


def test_delete_task_with_yes_flag(runner):
    """Test deleting a task with --yes flag."""
    with runner.isolated_filesystem():
        runner.invoke(cli, ["add", "Task to delete"])

        result = runner.invoke(cli, ["delete", "1", "--yes"])

        assert result.exit_code == 0
        assert "Task 1 deleted" in result.output

        # Verify task was deleted
        storage = TaskStorage()
        task = storage.get_task_by_id(1)
        assert task is None


def test_delete_task_with_confirmation(runner):
    """Test deleting a task with confirmation prompt."""
    with runner.isolated_filesystem():
        runner.invoke(cli, ["add", "Task to delete"])

        # Confirm deletion
        result = runner.invoke(cli, ["delete", "1"], input="y\n")

        assert result.exit_code == 0
        assert "Task 1 deleted" in result.output


def test_delete_task_cancel_confirmation(runner):
    """Test cancelling task deletion."""
    with runner.isolated_filesystem():
        runner.invoke(cli, ["add", "Task to keep"])

        # Cancel deletion
        result = runner.invoke(cli, ["delete", "1"], input="n\n")

        assert result.exit_code == 0
        assert "Deletion cancelled" in result.output

        # Verify task still exists
        storage = TaskStorage()
        task = storage.get_task_by_id(1)
        assert task is not None


def test_delete_task_not_found(runner):
    """Test deleting a non-existent task."""
    with runner.isolated_filesystem():
        result = runner.invoke(cli, ["delete", "999", "--yes"])

        assert result.exit_code != 0
        assert "Task 999 not found" in result.output


def test_edit_task_title(runner):
    """Test editing a task title."""
    with runner.isolated_filesystem():
        runner.invoke(cli, ["add", "Old title"])

        result = runner.invoke(cli, ["edit", "1", "--title", "New title"])

        assert result.exit_code == 0
        assert "Task 1 updated" in result.output

        storage = TaskStorage()
        task = storage.get_task_by_id(1)
        assert task.title == "New title"


def test_edit_task_description(runner):
    """Test editing a task description."""
    with runner.isolated_filesystem():
        runner.invoke(cli, ["add", "Task"])

        result = runner.invoke(cli, ["edit", "1", "-d", "New description"])

        assert result.exit_code == 0

        storage = TaskStorage()
        task = storage.get_task_by_id(1)
        assert task.description == "New description"


def test_edit_task_due_date(runner):
    """Test editing a task due date."""
    with runner.isolated_filesystem():
        runner.invoke(cli, ["add", "Task"])

        result = runner.invoke(cli, ["edit", "1", "--due", "2026-04-01"])

        assert result.exit_code == 0

        storage = TaskStorage()
        task = storage.get_task_by_id(1)
        assert task.due_date == "2026-04-01"


def test_edit_task_priority(runner):
    """Test editing a task priority."""
    with runner.isolated_filesystem():
        runner.invoke(cli, ["add", "Task"])

        result = runner.invoke(cli, ["edit", "1", "-p", "high"])

        assert result.exit_code == 0

        storage = TaskStorage()
        task = storage.get_task_by_id(1)
        assert task.priority == "high"


def test_edit_task_multiple_fields(runner):
    """Test editing multiple task fields at once."""
    with runner.isolated_filesystem():
        runner.invoke(cli, ["add", "Old task"])

        result = runner.invoke(
            cli,
            ["edit", "1", "--title", "New task", "-d", "Updated", "-p", "high"]
        )

        assert result.exit_code == 0

        storage = TaskStorage()
        task = storage.get_task_by_id(1)
        assert task.title == "New task"
        assert task.description == "Updated"
        assert task.priority == "high"


def test_edit_task_invalid_date(runner):
    """Test editing a task with invalid date."""
    with runner.isolated_filesystem():
        runner.invoke(cli, ["add", "Task"])

        result = runner.invoke(cli, ["edit", "1", "--due", "invalid"])

        assert result.exit_code != 0
        assert "Invalid date format" in result.output


def test_edit_task_no_fields(runner):
    """Test editing a task without specifying any fields."""
    with runner.isolated_filesystem():
        runner.invoke(cli, ["add", "Task"])

        result = runner.invoke(cli, ["edit", "1"])

        assert result.exit_code != 0
        assert "No fields specified" in result.output


def test_edit_task_not_found(runner):
    """Test editing a non-existent task."""
    with runner.isolated_filesystem():
        result = runner.invoke(cli, ["edit", "999", "--title", "New"])

        assert result.exit_code != 0
        assert "Task 999 not found" in result.output


def test_search_tasks_by_title(runner):
    """Test searching tasks by title."""
    with runner.isolated_filesystem():
        runner.invoke(cli, ["add", "Buy groceries"])
        runner.invoke(cli, ["add", "Buy tickets"])
        runner.invoke(cli, ["add", "Write report"])

        result = runner.invoke(cli, ["search", "buy"])

        assert result.exit_code == 0
        assert "Found 2 task(s)" in result.output
        assert "Buy groceries" in result.output
        assert "Buy tickets" in result.output
        assert "Write report" not in result.output


def test_search_tasks_by_description(runner):
    """Test searching tasks by description."""
    with runner.isolated_filesystem():
        runner.invoke(cli, ["add", "Task 1", "-d", "Important meeting"])
        runner.invoke(cli, ["add", "Task 2", "-d", "Regular work"])

        result = runner.invoke(cli, ["search", "meeting"])

        assert result.exit_code == 0
        assert "Task 1" in result.output
        assert "Task 2" not in result.output


def test_search_tasks_case_insensitive(runner):
    """Test that search is case-insensitive."""
    with runner.isolated_filesystem():
        runner.invoke(cli, ["add", "Buy GROCERIES"])

        result = runner.invoke(cli, ["search", "groceries"])

        assert result.exit_code == 0
        assert "Buy GROCERIES" in result.output


def test_search_tasks_no_matches(runner):
    """Test searching with no matches."""
    with runner.isolated_filesystem():
        runner.invoke(cli, ["add", "Task 1"])

        result = runner.invoke(cli, ["search", "nonexistent"])

        assert result.exit_code == 0
        assert "No tasks found matching" in result.output


def test_stats_empty(runner):
    """Test stats with no tasks."""
    with runner.isolated_filesystem():
        result = runner.invoke(cli, ["stats"])

        assert result.exit_code == 0
        assert "No tasks yet" in result.output


def test_stats_with_tasks(runner):
    """Test stats with various tasks."""
    with runner.isolated_filesystem():
        runner.invoke(cli, ["add", "Task 1", "-p", "high"])
        runner.invoke(cli, ["add", "Task 2", "-p", "medium"])
        runner.invoke(cli, ["add", "Task 3", "-p", "low"])
        runner.invoke(cli, ["done", "1"])

        result = runner.invoke(cli, ["stats"])

        assert result.exit_code == 0
        assert "Total tasks: 3" in result.output or "Total tasks:" in result.output
        assert "Todo:" in result.output or "todo" in result.output.lower()
        assert "Done:" in result.output or "done" in result.output.lower()
        assert "HIGH" in result.output or "high" in result.output.lower()
        assert "Completion rate" in result.output


def test_clear_no_completed_tasks(runner):
    """Test clearing when there are no completed tasks."""
    with runner.isolated_filesystem():
        runner.invoke(cli, ["add", "Task 1"])

        result = runner.invoke(cli, ["clear", "--yes"])

        assert result.exit_code == 0
        assert "No completed tasks" in result.output


def test_clear_with_yes_flag(runner):
    """Test clearing completed tasks with --yes flag."""
    with runner.isolated_filesystem():
        runner.invoke(cli, ["add", "Task 1"])
        runner.invoke(cli, ["add", "Task 2"])
        runner.invoke(cli, ["done", "1"])

        result = runner.invoke(cli, ["clear", "--yes"])

        assert result.exit_code == 0
        assert "Cleared" in result.output

        # Verify only todo task remains
        storage = TaskStorage()
        tasks = storage.load_tasks()
        assert len(tasks) == 1
        assert tasks[0].title == "Task 2"


def test_clear_with_confirmation(runner):
    """Test clearing with confirmation prompt."""
    with runner.isolated_filesystem():
        runner.invoke(cli, ["add", "Task 1"])
        runner.invoke(cli, ["done", "1"])

        result = runner.invoke(cli, ["clear"], input="y\n")

        assert result.exit_code == 0
        assert "Cleared" in result.output


def test_clear_cancel_confirmation(runner):
    """Test cancelling clear operation."""
    with runner.isolated_filesystem():
        runner.invoke(cli, ["add", "Task 1"])
        runner.invoke(cli, ["done", "1"])

        result = runner.invoke(cli, ["clear"], input="n\n")

        assert result.exit_code == 0
        assert "cancelled" in result.output

        # Verify task still exists
        storage = TaskStorage()
        tasks = storage.load_tasks()
        assert len(tasks) == 1
