"""Command-line interface for Task Manager."""

from datetime import datetime

import click

from task_manager.models import Task
from task_manager.storage import TaskStorage


# Priority colors
PRIORITY_COLORS = {
    "high": "red",
    "medium": "yellow",
    "low": "blue",
}


@click.group()
@click.version_option(version="0.1.0")
def cli():
    """
    Task Manager - A CLI task management tool for personal productivity.

    \b
    Examples:
      task add "Buy groceries" --due 2026-03-20 --priority high
      task list --status todo
      task done 1
      task edit 1 --title "New title"
      task search keyword
      task delete 1
    """
    pass


@cli.command()
@click.argument("title")
@click.option("--description", "-d", default="", help="Task description")
@click.option("--due", help="Due date in YYYY-MM-DD format")
@click.option(
    "--priority",
    "-p",
    type=click.Choice(["high", "medium", "low"], case_sensitive=False),
    default="medium",
    help="Task priority (default: medium)"
)
def add(title: str, description: str, due: str | None, priority: str):
    """
    Add a new task.

    \b
    Examples:
      task add "Buy groceries"
      task add "Submit report" --due 2026-03-20 --priority high
      task add "Meeting" -d "Discuss project timeline" -p high
    """
    storage = TaskStorage()
    task_id = storage.get_next_id()

    # Validate due date format if provided
    due_date = ""
    if due:
        try:
            datetime.strptime(due, "%Y-%m-%d")
            due_date = due
        except ValueError:
            click.secho(f"✗ Error: Invalid date format '{due}'. Use YYYY-MM-DD.", fg="red", err=True)
            raise click.Abort()

    task = Task(
        id=task_id,
        title=title,
        description=description,
        due_date=due_date,
        priority=priority.lower(),
    )

    storage.add_task(task)
    click.secho(f"✓ Task {task_id} added: ", fg="green", nl=False)
    click.echo(title)


@cli.command("list")
@click.option(
    "--status",
    type=click.Choice(["todo", "done"], case_sensitive=False),
    help="Filter by status (todo or done)"
)
@click.option(
    "--priority",
    "-p",
    type=click.Choice(["high", "medium", "low"], case_sensitive=False),
    help="Filter by priority (high, medium, or low)"
)
def list_tasks(status: str | None, priority: str | None):
    """
    List all tasks with optional filters.

    \b
    Examples:
      task list
      task list --status todo
      task list --priority high
      task list --status done --priority high
    """
    storage = TaskStorage()
    tasks = storage.load_tasks()

    # Apply filters
    if status:
        tasks = [task for task in tasks if task.status == status.lower()]
    if priority:
        tasks = [task for task in tasks if task.priority == priority.lower()]

    if not tasks:
        click.secho("No tasks found.", fg="yellow")
        return

    # Display tasks
    for task in tasks:
        # Status symbol with color
        if task.status == "done":
            click.secho("✓ ", fg="green", nl=False)
        else:
            click.secho("○ ", fg="white", nl=False)

        # Task ID
        click.secho(f"{task.id}. ", fg="cyan", nl=False)

        # Priority badge with color
        priority_color = PRIORITY_COLORS.get(task.priority, "white")
        click.secho(f"[{task.priority.upper()}] ", fg=priority_color, nl=False)

        # Title
        if task.status == "done":
            click.secho(task.title, fg="white", dim=True, nl=False)
        else:
            click.echo(task.title, nl=False)

        # Due date
        if task.due_date:
            click.secho(f" (due: {task.due_date})", fg="magenta", nl=False)

        click.echo()  # New line

        # Description
        if task.description:
            click.secho(f"   {task.description}", fg="white", dim=True)


@cli.command()
@click.argument("task_id", type=int)
def done(task_id: int):
    """
    Mark a task as done.

    \b
    Examples:
      task done 1
      task done 5
    """
    storage = TaskStorage()
    task = storage.get_task_by_id(task_id)

    if not task:
        click.secho(f"✗ Error: Task {task_id} not found.", fg="red", err=True)
        raise click.Abort()

    task.status = "done"
    task.updated_at = datetime.now().isoformat()
    storage.update_task(task)

    click.secho(f"✓ Task {task_id} marked as done: ", fg="green", nl=False)
    click.echo(task.title)


@cli.command()
@click.argument("task_id", type=int)
@click.option("--yes", "-y", is_flag=True, help="Skip confirmation prompt")
def delete(task_id: int, yes: bool):
    """
    Delete a task.

    \b
    Examples:
      task delete 1
      task delete 5 --yes
      task delete 3 -y
    """
    storage = TaskStorage()
    task = storage.get_task_by_id(task_id)

    if not task:
        click.secho(f"✗ Error: Task {task_id} not found.", fg="red", err=True)
        raise click.Abort()

    # Confirm deletion unless --yes flag is used
    if not yes:
        click.secho(f"Delete task {task_id}: ", fg="yellow", nl=False)
        click.echo(f"'{task.title}'?", nl=False)
        if not click.confirm(""):
            click.secho("Deletion cancelled.", fg="yellow")
            return

    storage.delete_task(task_id)
    click.secho(f"✓ Task {task_id} deleted: ", fg="green", nl=False)
    click.echo(task.title)


@cli.command()
@click.argument("task_id", type=int)
@click.option("--title", help="New title")
@click.option("--description", "-d", help="New description")
@click.option("--due", help="New due date in YYYY-MM-DD format")
@click.option(
    "--priority",
    "-p",
    type=click.Choice(["high", "medium", "low"], case_sensitive=False),
    help="New priority"
)
def edit(task_id: int, title: str | None, description: str | None, due: str | None, priority: str | None):
    """
    Edit a task's details.

    \b
    Examples:
      task edit 1 --title "New title"
      task edit 2 --priority high --due 2026-03-25
      task edit 3 -d "Updated description" -p low
    """
    storage = TaskStorage()
    task = storage.get_task_by_id(task_id)

    if not task:
        click.secho(f"✗ Error: Task {task_id} not found.", fg="red", err=True)
        raise click.Abort()

    # Track if anything was updated
    updated = False

    # Update fields if provided
    if title is not None:
        task.title = title
        updated = True

    if description is not None:
        task.description = description
        updated = True

    if due is not None:
        try:
            datetime.strptime(due, "%Y-%m-%d")
            task.due_date = due
            updated = True
        except ValueError:
            click.secho(f"✗ Error: Invalid date format '{due}'. Use YYYY-MM-DD.", fg="red", err=True)
            raise click.Abort()

    if priority is not None:
        task.priority = priority.lower()
        updated = True

    if not updated:
        click.secho("✗ Error: No fields specified to update.", fg="red", err=True)
        click.echo("Use --title, --description, --due, or --priority to update fields.")
        raise click.Abort()

    # Update timestamp and save
    task.updated_at = datetime.now().isoformat()
    storage.update_task(task)

    click.secho(f"✓ Task {task_id} updated: ", fg="green", nl=False)
    click.echo(task.title)


@cli.command()
@click.argument("keyword")
def search(keyword: str):
    """
    Search tasks by keyword in title or description.

    \b
    Examples:
      task search groceries
      task search "meeting notes"
      task search urgent
    """
    storage = TaskStorage()
    tasks = storage.load_tasks()

    # Case-insensitive search in title and description
    keyword_lower = keyword.lower()
    matching_tasks = [
        task for task in tasks
        if keyword_lower in task.title.lower() or keyword_lower in task.description.lower()
    ]

    if not matching_tasks:
        click.secho(f"No tasks found matching '", fg="yellow", nl=False)
        click.secho(keyword, fg="cyan", nl=False)
        click.secho("'.", fg="yellow")
        return

    click.secho(f"Found ", fg="green", nl=False)
    click.secho(f"{len(matching_tasks)}", fg="cyan", bold=True, nl=False)
    click.secho(f" task(s) matching '", fg="green", nl=False)
    click.secho(keyword, fg="cyan", nl=False)
    click.secho("':\n", fg="green")

    # Display matching tasks (same format as list)
    for task in matching_tasks:
        # Status symbol with color
        if task.status == "done":
            click.secho("✓ ", fg="green", nl=False)
        else:
            click.secho("○ ", fg="white", nl=False)

        # Task ID
        click.secho(f"{task.id}. ", fg="cyan", nl=False)

        # Priority badge with color
        priority_color = PRIORITY_COLORS.get(task.priority, "white")
        click.secho(f"[{task.priority.upper()}] ", fg=priority_color, nl=False)

        # Title
        if task.status == "done":
            click.secho(task.title, fg="white", dim=True, nl=False)
        else:
            click.echo(task.title, nl=False)

        # Due date
        if task.due_date:
            click.secho(f" (due: {task.due_date})", fg="magenta", nl=False)

        click.echo()  # New line

        # Description
        if task.description:
            click.secho(f"   {task.description}", fg="white", dim=True)


if __name__ == "__main__":
    cli()
