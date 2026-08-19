import sys
import json
import os
from datetime import datetime, timezone

from rich.console import Console
from rich.table import Table
from rich.panel import Panel

console = Console()

FILE_PATH = "tasks.json"


def load_tasks():
    """Reads tasks from tasks.json. Returns a list of dictionaries."""
    # 1. Check if the file exists on disk
    if not os.path.exists(FILE_PATH):
        return []

    # 2. Open and parse the JSON file safely
    try:
        with open(FILE_PATH, "r") as file:
            data = json.load(file)
            return data if isinstance(data, list) else []
    except json.JSONDecodeError:
        # If the file exists but contains corrupted/empty JSON, return empty list
        return []


def save_tasks(tasks):
    """Writes the list of task dictionaries back to tasks.json."""
    with open(FILE_PATH, "w") as file:
        # indent=4 formats the JSON cleanly with indentation for human readability
        json.dump(tasks, file, indent=4)


def get_status_badge(status: str) -> str:
    """Returns a styled status badge with icons."""
    if status == "done":
        return "[bold green]✔ done[/bold green]"
    elif status == "in-progress":
        return "[bold yellow]⏳ in-progress[/bold yellow]"
    else:
        return "[bold magenta]📌 todo[/bold magenta]"


def add_task(description):
    """Adds a new task to the list."""
    # Calculate next ID: find maximum existing ID or default to 1
    tasks = load_tasks()
    new_id = 1
    if len(tasks) > 0:
        new_id = max(task["id"] for task in tasks) + 1

    now = datetime.now(timezone.utc).isoformat()

    new_task = {
        "id": new_id,
        "description": description,
        "status": "todo",
        "createdAt": now,
        "updatedAt": now
    }

    # Add new task to the list and write to disk
    tasks.append(new_task)
    save_tasks(tasks)
    console.print(f"[bold green]✔[/bold green] Task added successfully (ID: [bold cyan]{new_id}[/bold cyan])")


def list_tasks(status_filter=None):
    tasks = load_tasks()

    if not tasks:
        console.print("[yellow]No tasks found.[/yellow]")
        return

    # Filter tasks if a status filter was provided (e.g., 'done', 'todo')
    if status_filter:
        valid_statuses = ["todo", "in-progress", "done"]
        if status_filter not in valid_statuses:
            console.print(f"[bold red]Error:[/bold red] Invalid status '[cyan]{status_filter}[/cyan]'. Choose from {valid_statuses}.")
            return
        tasks = [task for task in tasks if task["status"] == status_filter]
        if not tasks:
            console.print(f"[yellow]No tasks found with status '[cyan]{status_filter}[/cyan]'.[/yellow]")
            return

    # Format and print each task using a Rich Table
    table = Table(
        title="📋 [bold cyan]Task List[/bold cyan]",
        title_justify="left",
        header_style="bold cyan",
        border_style="bright_black",
        show_lines=True
    )

    table.add_column("ID", justify="center", style="bold white", width=6)
    table.add_column("Status", justify="center", width=18)
    table.add_column("Description", style="white", min_width=25)
    table.add_column("Created", justify="center", style="dim", width=18)
    table.add_column("Updated", justify="center", style="dim", width=18)

    for task in tasks:
        # Format timestamps nicely for display (YYYY-MM-DD HH:MM)
        created = task.get("createdAt", "")[:16].replace("T", " ")
        updated = task.get("updatedAt", "")[:16].replace("T", " ")

        table.add_row(
            str(task["id"]),
            get_status_badge(task["status"]),
            task["description"],
            created,
            updated
        )

    console.print(table)


def find_task_by_id(tasks, task_id):
    """Helper to locate a task dictionary by ID."""
    for task in tasks:
        if task["id"] == task_id:
            return task
    return None


def update_task(task_id, new_description):
    tasks = load_tasks()
    task = find_task_by_id(tasks, task_id)

    if not task:
        console.print(f"[bold red]Error:[/bold red] Task with ID [bold cyan]{task_id}[/bold cyan] not found.")
        return

    task["description"] = new_description
    task["updatedAt"] = datetime.now(timezone.utc).isoformat()
    save_tasks(tasks)
    console.print(f"[bold green]✔[/bold green] Task [bold cyan]{task_id}[/bold cyan] updated successfully.")


def update_status(task_id, new_status):
    tasks = load_tasks()
    task = find_task_by_id(tasks, task_id)

    if not task:
        console.print(f"[bold red]Error:[/bold red] Task with ID [bold cyan]{task_id}[/bold cyan] not found.")
        return

    task["status"] = new_status
    task["updatedAt"] = datetime.now(timezone.utc).isoformat()
    save_tasks(tasks)
    console.print(f"[bold green]✔[/bold green] Task [bold cyan]{task_id}[/bold cyan] marked as [bold]{new_status}[/bold].")


def delete_task(task_id):
    tasks = load_tasks()
    initial_length = len(tasks)

    # Keep all tasks EXCEPT the one with the target ID
    tasks = [task for task in tasks if task["id"] != task_id]

    if len(tasks) == initial_length:    
        console.print(f"[bold red]Error:[/bold red] Task with ID [bold cyan]{task_id}[/bold cyan] not found.")
        return
        
    save_tasks(tasks)
    console.print(f"[bold green]✔[/bold green] Task [bold cyan]{task_id}[/bold cyan] deleted successfully.")    


def parse_id(arg):
    """Safely converts a command-line argument to an integer ID."""
    try:
        return int(arg)
    except ValueError:
        console.print(f"[bold red]Error:[/bold red] Invalid ID '[cyan]{arg}[/cyan]'. ID must be a number.")
        return None


def show_help():
    """Prints the CLI help and command cheatsheet."""
    help_content = """
[bold cyan]Commands:[/bold cyan]
  [green]add[/green] [dim]"<description>"[/dim]              Add a new task
  [green]update[/green] [yellow]<id>[/yellow] [dim]"<new description>"[/dim]    Update task description
  [green]delete[/green] [yellow]<id>[/yellow]                        Delete a task
  [green]mark-in-progress[/green] [yellow]<id>[/yellow]              Mark task as in-progress
  [green]mark-done[/green] [yellow]<id>[/yellow]                     Mark task as done
  [green]list[/green] [dim][todo | in-progress | done][/dim]    List tasks (optional filter)

[bold cyan]Examples:[/bold cyan]
  python main.py add "Buy groceries"
  python main.py mark-in-progress 1
  python main.py mark-done 1
  python main.py list in-progress
"""
    console.print(Panel(help_content.strip(), title="🛠️ [bold]CLI Task Tracker[/bold]", border_style="cyan"))


def main():
    # If the user only typed "python main.py" (length is 1), show help
    if len(sys.argv) < 2:
        console.print("[bold red]Error:[/bold red] No command provided")
        show_help()
        return

    # Extract the command (e.g., 'add', 'list', 'delete')
    command = sys.argv[1]

    # 1. ADD
    if command == "add":
        if len(sys.argv) < 3 or not sys.argv[2].strip():
            console.print("[bold red]Error:[/bold red] Missing task description.")
            console.print('Usage: python main.py add "<description>"')
            return
        add_task(sys.argv[2].strip())

    # 2. UPDATE
    elif command == "update":
        if len(sys.argv) < 4 or not sys.argv[3].strip():
            console.print("[bold red]Error:[/bold red] Missing ID or new description.")
            console.print('Usage: python main.py update <id> "<new description>"')
            return
        task_id = parse_id(sys.argv[2])
        if task_id is not None:
            update_task(task_id, sys.argv[3].strip())

    # 3. DELETE
    elif command == "delete":
        if len(sys.argv) < 3:
            console.print("[bold red]Error:[/bold red] Missing task ID.")
            console.print("Usage: python main.py delete <id>")
            return
        task_id = parse_id(sys.argv[2])
        if task_id is not None:
            delete_task(task_id)

    # 4. MARK IN-PROGRESS
    elif command == "mark-in-progress":
        if len(sys.argv) < 3:
            console.print("[bold red]Error:[/bold red] Missing task ID.")
            console.print("Usage: python main.py mark-in-progress <id>")
            return
        task_id = parse_id(sys.argv[2])
        if task_id is not None:
            update_status(task_id, "in-progress")

    # 5. MARK DONE
    elif command == "mark-done":
        if len(sys.argv) < 3:
            console.print("[bold red]Error:[/bold red] Missing task ID.")
            console.print("Usage: python main.py mark-done <id>")
            return
        task_id = parse_id(sys.argv[2])
        if task_id is not None:
            update_status(task_id, "done")

    # 6. LIST
    elif command == "list":
        status_filter = sys.argv[2] if len(sys.argv) > 2 else None
        list_tasks(status_filter)

    # 7. HELP
    elif command in ("help", "--help", "-h"):
        show_help()

    # UNKNOWN COMMAND
    else:
        console.print(f"[bold red]Error:[/bold red] Unknown command '{command}'")
        show_help()


if __name__ == "__main__":
    main()