# AI Task Manager

AI Task Manager is a beginner-friendly Python command-line application that helps users create, save, retrieve, organize, update, complete, delete, and search tasks.

The app uses a local JSON file for storage and includes a simple AI-style smart sorting system that suggests categories and priorities based on task keywords and due dates.

This project is designed as a portfolio-ready Python project for entry-level software development, AI application development, automation, data analytics, and technical support roles.

---

## Features

- Add tasks
- Save tasks to a JSON file
- Retrieve saved tasks automatically
- Update existing tasks
- Mark tasks as in progress
- Mark tasks as complete
- Delete tasks
- Search tasks
- Smart category suggestions
- Smart priority suggestions
- Smart task sorting by status, priority, and due date

---

## Tech Stack

- Python
- JSON file storage
- Dataclasses
- Modular project structure
- Command-line interface

---

## Project Structure

```text
ai-task-manager/
│
├── main.py
├── README.md
├── requirements.txt
├── .gitignore
│
└── task_manager/
    ├── __init__.py
    ├── task.py
    ├── storage.py
    ├── smart_sorter.py
    ├── task_service.py
    └── cli.py
```

---

## How to Run

### 1. Create a virtual environment

```bash
python -m venv .venv
```

### 2. Activate the virtual environment

Windows:

```bash
.venv\Scripts\activate
```

Mac or Linux:

```bash
source .venv/bin/activate
```

### 3. Install requirements

```bash
pip install -r requirements.txt
```

### 4. Run the app

```bash
python main.py
```

---

## How Smart Sorting Works

The app uses rule-based logic to suggest task categories and priorities.

Tasks are sorted by:

1. Status
2. Priority
3. Due date

---

## Resume Bullet

Built a Python task management application that saves and retrieves tasks with JSON storage, supports task updates and completion tracking, and includes AI-style smart sorting for priority and category suggestions.

---

## Future Improvements

- Add Google Gemini API integration for real AI task sorting
- Add recurring tasks
- Add reminders
- Add SQLite database storage
- Add Flask web app version
- Add user accounts and login
- Deploy online as a real productivity app

---

## Author

Marcus Regehr
