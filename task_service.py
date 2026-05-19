"""
Task service module.
"""

from datetime import datetime
from task_manager.task import Task


class TaskService:
    """Controls task actions."""

    def __init__(self, storage, sorter):
        self.storage = storage
        self.sorter = sorter
        self.tasks = self.storage.load_tasks()

    def _get_next_id(self):
        """Get the next available task ID."""
        if not self.tasks:
            return 1

        return max(task.id for task in self.tasks) + 1

    def add_task(self, title, description="", due_date=None, category=None, priority=None):
        """Add a new task."""
        if not category:
            category = self.sorter.suggest_category(title, description)

        if not priority:
            priority = self.sorter.suggest_priority(title, description, due_date)

        task = Task(
            id=self._get_next_id(),
            title=title,
            description=description,
            category=category,
            priority=priority,
            status="Not Started",
            created_at=datetime.now().isoformat(timespec="seconds"),
            due_date=due_date,
        )

        self.tasks.append(task)
        self.storage.save_tasks(self.tasks)

        return task

    def list_tasks(self, smart_sort=True):
        """Return all tasks."""
        if smart_sort:
            return self.sorter.sort_tasks(self.tasks)

        return self.tasks

    def find_task(self, task_id):
        """Find a task by ID."""
        for task in self.tasks:
            if task.id == task_id:
                return task

        return None

    def update_task(self, task_id, title=None, description=None, due_date=None, category=None, priority=None):
        """Update an existing task."""
        task = self.find_task(task_id)

        if not task:
            return None

        if title:
            task.title = title

        if description is not None:
            task.description = description

        if due_date is not None:
            task.due_date = due_date

        if category:
            task.category = category

        if priority:
            task.priority = priority

        self.storage.save_tasks(self.tasks)
        return task

    def mark_in_progress(self, task_id):
        """Mark a task as in progress."""
        task = self.find_task(task_id)

        if not task:
            return None

        task.status = "In Progress"
        self.storage.save_tasks(self.tasks)
        return task

    def mark_complete(self, task_id):
        """Mark a task as complete."""
        task = self.find_task(task_id)

        if not task:
            return None

        task.status = "Complete"
        self.storage.save_tasks(self.tasks)
        return task

    def delete_task(self, task_id):
        """Delete a task by ID."""
        task = self.find_task(task_id)

        if not task:
            return False

        self.tasks.remove(task)
        self.storage.save_tasks(self.tasks)
        return True

    def search_tasks(self, keyword):
        """Search tasks by keyword."""
        keyword = keyword.lower()

        return [
            task for task in self.tasks
            if keyword in task.title.lower()
            or keyword in task.description.lower()
            or keyword in task.category.lower()
            or keyword in task.status.lower()
        ]
