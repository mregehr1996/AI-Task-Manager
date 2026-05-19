"""
Storage module.
"""

import json
from pathlib import Path
from task_manager.task import Task


class TaskStorage:
    """Handles saving and loading task data."""

    def __init__(self, file_path):
        self.file_path = Path(file_path)

    def load_tasks(self):
        """Load tasks from the JSON file."""
        if not self.file_path.exists():
            return []

        try:
            with self.file_path.open("r", encoding="utf-8") as file:
                data = json.load(file)

            return [Task.from_dict(item) for item in data]

        except json.JSONDecodeError:
            print("Warning: tasks.json is damaged or empty. Starting with no tasks.")
            return []

    def save_tasks(self, tasks):
        """Save tasks to the JSON file."""
        data = [task.to_dict() for task in tasks]

        with self.file_path.open("w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)
