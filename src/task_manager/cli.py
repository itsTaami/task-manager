"""Command-line interface for Task Manager."""

import click


@click.group()
@click.version_option(version="0.1.0")
def cli():
    """Task Manager - A CLI task management tool for personal productivity."""
    pass


if __name__ == "__main__":
    cli()
