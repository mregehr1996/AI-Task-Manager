"""
Task model module.
"""

from dataclasses import dataclass, asdict
from datetime import datetime
from typing import Optional


@dataclass
class Task:
    """Represents a single task."""
    id: int
    title: str
    description: str
    category: str
    priority: str
    status: str
    created_at: str
    due_date: Optional[str] = None

    def to_dict(self):
        """Convert a Task object into a dictionary."""
        return asdict(self)

    @staticmethod
    def from_dict(data):
        """Create a Task object from a dictionary."""
        return Task(
            id=data["id"],
            title=data["title"],
            description=data.get("description", ""),
            category=data.get("category", "General"),
            priority=data.get("priority", "Medium"),
            status=data.get("status", "Not Started"),
            created_at=data.get("created_at", datetime.now().isoformat()),
            due_date=data.get("due_date"),
        )
