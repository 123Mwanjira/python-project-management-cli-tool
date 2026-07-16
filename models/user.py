"""
user.py

Defines the User class for the project management system.
"""

from models.person import Person


class User(Person):
    """
    Represents a user who can own multiple projects.
    """

    id_counter = 1

    def __init__(self, name, email):
        super().__init__(name, email)
        self.id = User.id_counter
        User.id_counter += 1
        self.projects = []

    def add_project(self, project):
        """
        Add a project to this user.
        """
        self.projects.append(project)

    def to_dict(self):
        """
        Convert the user object into a dictionary for JSON storage.
        """
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email,
            "projects": [project.to_dict() for project in self.projects]
        }

    def __str__(self):
        """
        Return a readable string representation.
        """
        return f"User {self.id}: {self.name} ({self.email})"