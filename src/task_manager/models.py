"""Data models for Task Manager."""

from dataclasses import dataclass, field
from datetime import datetime
from typing import Literal


@dataclass
class Task:
    """
    Represents a task in the task manager.

    Attributes:
        id: Unique identifier for the task
        title: Brief description of the task
        description: Detailed description of the task
        due_date: Due date in ISO format (YYYY-MM-DD)
        priority: Task priority (high, medium, or low)
        status: Current status (todo or done)
        created_at: Timestamp when task was created
        updated_at: Timestamp when task was last updated
    """
    id: int
    title: str
    description: str = ""
    due_date: str = ""
    priority: Literal["high", "medium", "low"] = "medium"
    status: Literal["todo", "done"] = "todo"
    created_at: str = field(default_factory=lambda: datetime.now().isoformat())
    updated_at: str = field(default_factory=lambda: datetime.now().isoformat())

    def to_dict(self) -> dict:
        """Convert task to dictionary for JSON serialization."""
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "due_date": self.due_date,
            "priority": self.priority,
            "status": self.status,
            "created_at": self.created_at,
            "updated_at": self.updated_at,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Task":
        """Create a Task instance from a dictionary."""
        return cls(
            id=data["id"],
            title=data["title"],
            description=data.get("description", ""),
            due_date=data.get("due_date", ""),
            priority=data.get("priority", "medium"),
            status=data.get("status", "todo"),
            created_at=data.get("created_at", datetime.now().isoformat()),
            updated_at=data.get("updated_at", datetime.now().isoformat()),
        )
