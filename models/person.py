"""
person.py

Defines the base Person class for the project management system.
"""


class Person:
    """Represents a generic person."""

    def __init__(self, name, email):
        self.name = name
        self.email = email

    @property
    def name(self):
        """Get the person's name."""
        return self._name

    @name.setter
    def name(self, value):
        """Set and validate the person's name."""
        if not value.strip():
            raise ValueError("Name cannot be empty.")
        self._name = value

    @property
    def email(self):
        """Get the person's email."""
        return self._email

    @email.setter
    def email(self, value):
        """Set and validate the person's email."""
        if "@" not in value:
            raise ValueError("Invalid email address.")
        self._email = value

    def __str__(self):
        """Return a readable string representation."""
        return f"{self.name} ({self.email})"`