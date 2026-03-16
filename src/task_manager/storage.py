"""Storage utilities for Task Manager."""

import json
import os
from pathlib import Path
from typing import List

from task_manager.models import Task


class TaskStorage:
    """
    Handles reading and writing tasks to a JSON file.

    Attributes:
        filepath: Path to the JSON file storing tasks
    """

    def __init__(self, filepath: str = "tasks.json"):
        """
        Initialize TaskStorage with a file path.

        Args:
            filepath: Path to the JSON file (default: tasks.json)
        """
        self.filepath = Path(filepath)

    def load_tasks(self) -> List[Task]:
        """
        Load all tasks from the JSON file.

        Returns:
            List of Task objects

        Raises:
            json.JSONDecodeError: If the file contains invalid JSON
        """
        if not self.filepath.exists():
            return []

        # Check if file is empty
        if self.filepath.stat().st_size == 0:
            return []

        try:
            with open(self.filepath, "r", encoding="utf-8") as f:
                data = json.load(f)
                tasks = [Task.from_dict(task_data) for task_data in data.get("tasks", [])]
                return tasks
        except json.JSONDecodeError as e:
            raise json.JSONDecodeError(
                f"Invalid JSON in {self.filepath}: {e.msg}",
                e.doc,
                e.pos
            )

    def save_tasks(self, tasks: List[Task]) -> None:
        """
        Save tasks to the JSON file.

        Args:
            tasks: List of Task objects to save

        Raises:
            OSError: If the file cannot be written
        """
        data = {
            "tasks": [task.to_dict() for task in tasks]
        }

        # Create parent directory if it doesn't exist
        self.filepath.parent.mkdir(parents=True, exist_ok=True)

        with open(self.filepath, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

    def get_next_id(self) -> int:
        """
        Get the next available task ID.

        Returns:
            Next available ID (1 if no tasks exist)
        """
        tasks = self.load_tasks()
        if not tasks:
            return 1
        return max(task.id for task in tasks) + 1

    def add_task(self, task: Task) -> None:
        """
        Add a new task to storage.

        Args:
            task: Task object to add
        """
        tasks = self.load_tasks()
        tasks.append(task)
        self.save_tasks(tasks)

    def get_task_by_id(self, task_id: int) -> Task | None:
        """
        Get a task by its ID.

        Args:
            task_id: ID of the task to retrieve

        Returns:
            Task object if found, None otherwise
        """
        tasks = self.load_tasks()
        for task in tasks:
            if task.id == task_id:
                return task
        return None

    def update_task(self, updated_task: Task) -> bool:
        """
        Update an existing task.

        Args:
            updated_task: Task object with updated values

        Returns:
            True if task was updated, False if not found
        """
        tasks = self.load_tasks()
        for i, task in enumerate(tasks):
            if task.id == updated_task.id:
                tasks[i] = updated_task
                self.save_tasks(tasks)
                return True
        return False

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by its ID.

        Args:
            task_id: ID of the task to delete

        Returns:
            True if task was deleted, False if not found
        """
        tasks = self.load_tasks()
        original_length = len(tasks)
        tasks = [task for task in tasks if task.id != task_id]

        if len(tasks) < original_length:
            self.save_tasks(tasks)
            return True
        return False
