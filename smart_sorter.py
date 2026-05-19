"""
Smart sorter module.

This file gives the project an AI-style sorting system.
It does not require an API key yet.

Later, this module can be upgraded to use Gemini, OpenAI, or another AI model.
"""

from datetime import datetime


class SmartSorter:
    """Sorts and categorizes tasks using simple rule-based intelligence."""

    PRIORITY_SCORE = {
        "High": 1,
        "Medium": 2,
        "Low": 3,
    }

    STATUS_SCORE = {
        "In Progress": 1,
        "Not Started": 2,
        "Complete": 3,
    }

    KEYWORD_CATEGORIES = {
        "School": ["homework", "assignment", "class", "study", "exam", "quiz", "project"],
        "Work": ["shift", "manager", "customer", "inventory", "schedule", "report"],
        "Coding": ["python", "code", "github", "debug", "program", "app", "api"],
        "Health": ["workout", "doctor", "exercise", "meal", "diet", "sleep"],
        "Family": ["child", "family", "appointment", "home", "kids"],
        "Finance": ["bill", "budget", "rent", "payment", "money", "bank"],
    }

    def suggest_category(self, title, description):
        """Suggest a category based on keywords."""
        text = f"{title} {description}".lower()

        for category, keywords in self.KEYWORD_CATEGORIES.items():
            for keyword in keywords:
                if keyword in text:
                    return category

        return "General"

    def suggest_priority(self, title, description, due_date=None):
        """Suggest priority using simple rules."""
        text = f"{title} {description}".lower()

        urgent_words = ["urgent", "important", "asap", "today", "deadline", "late"]
        low_words = ["someday", "eventually", "optional", "later"]

        if any(word in text for word in urgent_words):
            return "High"

        if due_date:
            try:
                due = datetime.fromisoformat(due_date)
                days_until_due = (due - datetime.now()).days

                if days_until_due <= 1:
                    return "High"
                if days_until_due <= 7:
                    return "Medium"
            except ValueError:
                pass

        if any(word in text for word in low_words):
            return "Low"

        return "Medium"

    def sort_tasks(self, tasks):
        """Sort tasks by status, priority, and due date."""
        return sorted(
            tasks,
            key=lambda task: (
                self.STATUS_SCORE.get(task.status, 99),
                self.PRIORITY_SCORE.get(task.priority, 99),
                task.due_date or "9999-12-31",
            ),
        )
