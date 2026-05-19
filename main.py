"""
AI Task Manager

Run this file to start the app:

python main.py
"""

from task_manager.storage import TaskStorage
from task_manager.task_service import TaskService
from task_manager.smart_sorter import SmartSorter
from task_manager.cli import TaskManagerCLI


def main():
    """Start the AI Task Manager app."""
    storage = TaskStorage("tasks.json")
    sorter = SmartSorter()
    service = TaskService(storage, sorter)
    cli = TaskManagerCLI(service)
    cli.run()


if __name__ == "__main__":
    main()
