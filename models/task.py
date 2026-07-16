"""
task.py

Defines the Task class for the project management system.
"""


class Task:
    """
    Represents a task that belongs to a project.
    """

    id_counter = 1

    def __init__(self, title, assigned_to="", status="Pending"):
        self.id = Task.id_counter
        Task.id_counter += 1

        self.title = title
        self.assigned_to = assigned_to
        self.status = status

    @property
    def title(self):
        """Return the task title."""
        return self._title

    @title.setter
    def title(self, value):
        """Validate and set the task title."""
        if not value.strip():
            raise ValueError("Task title cannot be empty.")
        self._title = value

    def mark_complete(self):
        """Mark the task as completed."""
        self.status = "Completed"

    def to_dict(self):
        """Convert the task into a dictionary."""
        return {
            "id": self.id,
            "title": self.title,
            "assigned_to": self.assigned_to,
            "status": self.status
        }

    def __str__(self):
        """Return a readable string representation."""
        return (
            f"Task {self.id}: {self.title} "
            f"[{self.status}] Assigned to: {self.assigned_to}"
        )