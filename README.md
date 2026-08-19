# CLI Task Tracker

<a href="https://roadmap.sh/projects/task-tracker" target="_blank">
  <img src="https://img.shields.io/badge/roadmap.sh-Task%20Tracker-blue" alt="roadmap.sh Task Tracker">
</a>

## 📖 Description

**CLI Task Tracker** is a simple, lightweight command-line interface application to track and manage your daily tasks.  
Built to complete the [roadmap.sh Task Tracker project](https://roadmap.sh/projects/task-tracker), it allows you to **add, update, delete, list, and track task statuses** directly from your terminal with formatted tables and color-coded badges.

---

## 📸 Preview

### Managing Tasks (Add, Mark Status, Delete)
![Task CLI Commands](img1.png)

### Task List & Command Help Panel
![Task List and Help Panel](img2.png)

---

## ✨ Features

- **Add a Task** → Create tasks with descriptions. Automatically generates an incremental ID and assigns a default `todo` status with UTC timestamps.
- **Update a Task** → Modify the description of an existing task.
- **Mark as In-Progress** → Change a task’s status to `in-progress`.
- **Mark as Done** → Change a task’s status to `done`.
- **Delete a Task** → Remove a task by its ID.
- **List Tasks** → Display tasks in a styled table with status badges (`📌 todo`, `⏳ in-progress`, `✔ done`) or filter by status (`todo`, `in-progress`, `done`).
- **Data Persistence** → Automatically saves and loads all tasks from a local `tasks.json` file.

---

## 🗂 Project Structure

- **`main.py`** → Core CLI application
  - `main()` → Entry point, parses command-line arguments and handles routing.
  - `load_tasks()` → Reads and parses tasks from `tasks.json`.
  - `save_tasks(tasks)` → Writes tasks back to `tasks.json`.
  - `add_task(description)` → Creates and saves a new task.
  - `update_task(task_id, new_description)` → Updates a task description.
  - `update_status(task_id, new_status)` → Updates task status (`in-progress` / `done`).
  - `delete_task(task_id)` → Deletes a task by ID.
  - `list_tasks(status_filter=None)` → Renders a Rich table of tasks with optional filters.
  - `show_help()` → Displays a command guide panel.

- **`tasks.json`** → Persistent JSON database file.
- **`task-cli.bat`** → Windows batch runner script (`task-cli <command>`).
- **`test_task_cli.py`** → Unit test suite verifying core logic, JSON storage, and CLI routing.

---

## ⚡ Installation

1. Clone or download the repository.
2. Install the required `rich` dependency:

```bash
pip install rich
```

---

## 🚀 Usage

```bash
# Add a new task
$ python main.py add "Buy groceries"

# Update a task description
$ python main.py update <id> "New description"

# Mark a task status
$ python main.py mark-in-progress <id>
$ python main.py mark-done <id>

# Delete a task
$ python main.py delete <id>

# List all tasks
$ python main.py list

# List tasks by status
$ python main.py list todo
$ python main.py list in-progress
$ python main.py list done

# Show help menu
$ python main.py help
```

> **Windows Shortcut:** You can also run commands using `task-cli <command>` (e.g. `task-cli add "New Task"`).

---

## 🧪 Running Tests

Run the test suite to verify all features:

```bash
python -m unittest test_task_cli.py -v
```

---

## 📜 License

This project is licensed under the **MIT License**.
