"""
CLI module.
"""


class TaskManagerCLI:
    """Command-line interface for the task manager."""

    def __init__(self, service):
        self.service = service

    def run(self):
        """Start the command-line menu."""
        while True:
            self.show_menu()
            choice = input("Choose an option: ").strip()

            if choice == "1":
                self.add_task()
            elif choice == "2":
                self.view_tasks()
            elif choice == "3":
                self.update_task()
            elif choice == "4":
                self.mark_in_progress()
            elif choice == "5":
                self.mark_complete()
            elif choice == "6":
                self.delete_task()
            elif choice == "7":
                self.search_tasks()
            elif choice == "8":
                print("\nGood work. Stay organized and keep building.")
                break
            else:
                print("\nInvalid choice. Please choose a number from 1 to 8.")

    def show_menu(self):
        """Print the menu."""
        print("\n" + "=" * 60)
        print("AI Task Manager")
        print("=" * 60)
        print("1. Add task")
        print("2. View tasks")
        print("3. Update task")
        print("4. Mark task as in progress")
        print("5. Mark task as complete")
        print("6. Delete task")
        print("7. Search tasks")
        print("8. Exit")
        print("=" * 60)

    def add_task(self):
        """Add a task through user input."""
        print("\nAdd New Task")
        title = input("Title: ").strip()
        description = input("Description: ").strip()
        due_date = input("Due date YYYY-MM-DD, or leave blank: ").strip()

        if not title:
            print("Task title is required.")
            return

        if due_date == "":
            due_date = None

        task = self.service.add_task(title, description, due_date)

        print(f"\nTask added with ID {task.id}.")
        print(f"Suggested category: {task.category}")
        print(f"Suggested priority: {task.priority}")

    def view_tasks(self):
        """Display tasks."""
        tasks = self.service.list_tasks(smart_sort=True)

        if not tasks:
            print("\nNo tasks found.")
            return

        print("\nTasks Smart Sorted")
        print("-" * 60)

        for task in tasks:
            self.print_task(task)

    def update_task(self):
        """Update a task."""
        task_id = self.get_task_id()

        if task_id is None:
            return

        task = self.service.find_task(task_id)

        if not task:
            print("\nTask not found.")
            return

        print("\nLeave a field blank to keep the current value.")

        title = input(f"New title [{task.title}]: ").strip()
        description = input(f"New description [{task.description}]: ").strip()
        due_date = input(f"New due date [{task.due_date}]: ").strip()
        category = input(f"New category [{task.category}]: ").strip()
        priority = input(f"New priority High, Medium, Low [{task.priority}]: ").strip()

        updated = self.service.update_task(
            task_id=task_id,
            title=title or None,
            description=description if description != "" else None,
            due_date=due_date if due_date != "" else None,
            category=category or None,
            priority=priority or None,
        )

        if updated:
            print("\nTask updated.")
        else:
            print("\nTask not found.")

    def mark_in_progress(self):
        """Mark a task as in progress."""
        task_id = self.get_task_id()

        if task_id is None:
            return

        task = self.service.mark_in_progress(task_id)

        if task:
            print("\nTask marked as in progress.")
        else:
            print("\nTask not found.")

    def mark_complete(self):
        """Mark a task as complete."""
        task_id = self.get_task_id()

        if task_id is None:
            return

        task = self.service.mark_complete(task_id)

        if task:
            print("\nTask marked as complete.")
        else:
            print("\nTask not found.")

    def delete_task(self):
        """Delete a task."""
        task_id = self.get_task_id()

        if task_id is None:
            return

        deleted = self.service.delete_task(task_id)

        if deleted:
            print("\nTask deleted.")
        else:
            print("\nTask not found.")

    def search_tasks(self):
        """Search for tasks."""
        keyword = input("\nSearch keyword: ").strip()

        if not keyword:
            print("Search keyword is required.")
            return

        results = self.service.search_tasks(keyword)

        if not results:
            print("\nNo matching tasks found.")
            return

        print("\nSearch Results")
        print("-" * 60)

        for task in results:
            self.print_task(task)

    def get_task_id(self):
        """Get and validate task ID input."""
        try:
            return int(input("\nEnter task ID: ").strip())
        except ValueError:
            print("Please enter a valid number.")
            return None

    def print_task(self, task):
        """Print one task."""
        print(f"ID: {task.id}")
        print(f"Title: {task.title}")
        print(f"Description: {task.description}")
        print(f"Category: {task.category}")
        print(f"Priority: {task.priority}")
        print(f"Status: {task.status}")
        print(f"Due Date: {task.due_date}")
        print(f"Created At: {task.created_at}")
        print("-" * 60)
