import typer
import requests
import sys
from typing import Optional
from rich.console import Console
from rich.table import Table
from datetime import datetime

app = typer.Typer(help="Task Management CLI")
console = Console()
BASE_URL = "http://127.0.0.1:8000"

def check_connection():
    try:
        requests.get(f"{BASE_URL}/", timeout=2)
    except requests.ConnectionError:
        console.print("[bold red]Connection Error:[/bold red] Cannot connect to server.")
        console.print("Please start the server with: [cyan]python -m app.main[/cyan]")
        sys.exit(1)

@app.command()
def add(
    title: str = typer.Option(..., "--title", "-t", help="Title of your task"),
    desc: Optional[str] = typer.Option(None, "--desc", "-d", help="Short description"),
    priority: str = typer.Option("medium", "--priority", "-p", help="low | medium | high"),
    due: Optional[str] = typer.Option(None, "--due", help="Date in YYYY-MM-DD format"),
):
    """ Create a brand new task """
    check_connection()
    
    payload = {
        "title": title,
        "description": desc,
        "priority": priority.lower()
    }
    
    if due:
        try:
            payload["due_date"] = datetime.strptime(due, "%Y-%m-%d").isoformat()
        except ValueError:
            console.print("[red]Invalid date format. Please use YYYY-MM-DD.[/red]")
            return

    response = requests.post(f"{BASE_URL}/tasks/", json=payload)
    if response.status_code == 200:
        task = response.json()
        console.print(f"[green]Task created with ID: [bold]{task['id']}[/bold][/green]")
    else:
        console.print(f"[red]Task not created: {response.text}[/red]")

@app.command()
def list_tasks(
    status: Optional[str] = typer.Option(None, "--status", help="Filter by status"),
    priority: Optional[str] = typer.Option(None, "--priority", help="Filter by priority"),
):
    """ Show all tasks with optional filters """
    check_connection()
    
    params = {}
    if status: params["status"] = status
    if priority: params["priority"] = priority

    console.print("[italic cyan]Getting tasks...[/italic cyan]")
    response = requests.get(f"{BASE_URL}/tasks/", params=params)
    
    if response.status_code == 200:
        tasks = response.json()
        if not tasks:
            console.print("[yellow]No tasks found.[/yellow]")
            return

        table = Table(title="Your Tasks", header_style="bold magenta")
        table.add_column("ID", style="dim", width=4)
        table.add_column("Title", style="bold white")
        table.add_column("Status", style="bold")
        table.add_column("Priority", style="italic")
        table.add_column("Due Date", justify="right")

        for task in tasks:
            status_str = task['status']
            if status_str == 'completed':
                status_color = "green"
            elif status_str == 'in_progress':
                status_color = "blue"
            else:
                status_color = "yellow"

            due_date = task.get("due_date")
            due_str = datetime.fromisoformat(due_date.replace("Z", "+00:00")).strftime("%b %d, %Y") if due_date else "-"
            
            table.add_row(
                str(task["id"]),
                task["title"],
                f"[{status_color}]{status_str}[/{status_color}]",
                task["priority"],
                due_str
            )
        console.print(table)
    else:
        console.print("[red]Error fetching tasks.[/red]")

@app.command()
def complete(task_id: int = typer.Argument(..., help="The ID of the task")):
    """ Toggle task completion """
    check_connection()
    response = requests.patch(f"{BASE_URL}/tasks/{task_id}/toggle")
    if response.status_code == 200:
        task = response.json()
        console.print(f"[green]Task {task_id} is now: [bold]{task['status']}[/bold][/green]")
    else:
        console.print(f"[red]Task {task_id} not found.[/red]")

@app.command()
def delete(task_id: int = typer.Argument(..., help="The ID of the task to drop")):
    """ Permanent deletion of a task """
    check_connection()
    if typer.confirm(f"Are you sure you want to delete task {task_id}?"):
        response = requests.delete(f"{BASE_URL}/tasks/{task_id}")
        if response.status_code == 200:
            console.print(f"[bold green]Task {task_id} deleted.[/bold green]")
        else:
            console.print(f"[red]Delete failed.[/red]")

if __name__ == "__main__":
    app()
