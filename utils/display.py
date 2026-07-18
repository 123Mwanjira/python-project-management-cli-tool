"""
display.py

Display helper functions using Rich.
"""

from rich.console import Console
from rich.table import Table

console = Console()


def display_users(users):
    """
    Display users in a Rich table.
    """
    table = Table(title="Users")

    table.add_column("ID", style="cyan", justify="center")
    table.add_column("Name", style="green")
    table.add_column("Email", style="magenta")

    for user in users:
        table.add_row(
            str(user["id"]),
            user["name"],
            user["email"]
        )

    console.print(table)


def display_tasks(tasks):
    """
    Display tasks in a Rich table.
    """
    table = Table(title="Tasks")

    table.add_column("ID", style="cyan", justify="center")
    table.add_column("Title", style="green")
    table.add_column("Assigned To", style="yellow")
    table.add_column("Status", style="magenta")

    for task in tasks:
        table.add_row(
            str(task["id"]),
            task["title"],
            task["assigned_to"],
            task["status"]
        )

    console.print(table)


