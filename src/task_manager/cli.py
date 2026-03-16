"""Command-line interface for Task Manager."""

from datetime import datetime

import click

from task_manager.models import Task
from task_manager.storage import TaskStorage


@click.group()
@click.version_option(version="0.1.0")
def cli():
    """Task Manager - A CLI task management tool for personal productivity."""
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
    help="Task priority"
)
def add(title: str, description: str, due: str | None, priority: str):
    """Add a new task."""
    storage = TaskStorage()
    task_id = storage.get_next_id()

    # Validate due date format if provided
    due_date = ""
    if due:
        try:
            datetime.strptime(due, "%Y-%m-%d")
            due_date = due
        except ValueError:
            click.echo(f"Error: Invalid date format '{due}'. Use YYYY-MM-DD.", err=True)
            raise click.Abort()

    task = Task(
        id=task_id,
        title=title,
        description=description,
        due_date=due_date,
        priority=priority.lower(),
    )

    storage.add_task(task)
    click.echo(f"Task {task_id} added: {title}")


if __name__ == "__main__":
    cli()
