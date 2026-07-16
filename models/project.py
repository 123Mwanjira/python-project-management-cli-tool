"""
project.py

Defines the Project class for the project management system.
"""

from models.task import Task


class Project:
    """
    Represents a project that contains multiple tasks.
    """

    id_counter = 1

    def __init__(self, title, description, due_date):
        self.id = Project.id_counter
        Project.id_counter += 1

        self.title = title
        self.description = description
        self.due_date = due_date
        self.tasks = []

    @property
    def title(self):
        """Return the project title."""
        return self._title

    @title.setter
    def title(self, value):
        """Validate and set the project title."""
        if not value.strip():
            raise ValueError("Project title cannot be empty.")
        self._title = value

    def add_task(self, task):
        """
        Add a task to this project.
        """
        if isinstance(task, Task):
            self.tasks.append(task)
        else:
            raise TypeError("Only Task objects can be added.")

    def complete_task(self, task_id):
        """
        Mark a task as completed using its ID.
        """
        for task in self.tasks:
            if task.id == task_id:
                task.mark_complete()
                return True
        return False

    def to_dict(self):
        """
        Convert the project into a dictionary.
        """
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "due_date": self.due_date,
            "tasks": [task.to_dict() for task in self.tasks]
        }

    def __str__(self):
        """
        Return a readable string representation.
        """
        return (
            f"Project {self.id}: {self.title}\n"
            f"Description: {self.description}\n"
            f"Due Date: {self.due_date}\n"
            f"Tasks: {len(self.tasks)}"
        )