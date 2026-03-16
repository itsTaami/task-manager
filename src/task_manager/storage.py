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
            ValueError: If the task data is malformed
        """
        if not self.filepath.exists():
            return []

        # Check if file is empty
        if self.filepath.stat().st_size == 0:
            return []

        try:
            with open(self.filepath, "r", encoding="utf-8") as f:
                data = json.load(f)

                # Validate structure
                if not isinstance(data, dict):
                    raise ValueError(f"Invalid data structure in {self.filepath}: expected dict, got {type(data).__name__}")

                if "tasks" not in data:
                    # If no tasks key, assume empty task list
                    return []

                if not isinstance(data["tasks"], list):
                    raise ValueError(f"Invalid tasks structure in {self.filepath}: expected list, got {type(data['tasks']).__name__}")

                # Load tasks with error handling for individual tasks
                tasks = []
                for i, task_data in enumerate(data["tasks"]):
                    try:
                        task = Task.from_dict(task_data)
                        tasks.append(task)
                    except (KeyError, TypeError) as e:
                        # Log warning but continue loading other tasks
                        import sys
                        print(f"Warning: Skipping malformed task at index {i}: {e}", file=sys.stderr)
                        continue

                return tasks

        except json.JSONDecodeError as e:
            raise json.JSONDecodeError(
                f"Invalid JSON in {self.filepath}: {e.msg}. Try deleting the file to start fresh.",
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
