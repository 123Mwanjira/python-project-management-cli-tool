"""
file_handler.py

Utility functions for loading and saving project data.
"""

import json
import os


DATABASE_FILE = "data/database.json"


def load_data():
    """
    Load data from the JSON database.

    Returns:
        dict: The stored project management data.
    """

    if not os.path.exists(DATABASE_FILE):
        return {"users": []}

    try:
        with open(DATABASE_FILE, "r", encoding="utf-8") as file:
            return json.load(file)

    except json.JSONDecodeError:
        return {"users": []}


def save_data(data):
    """
    Save project management data to the JSON database.

    Args:
        data (dict): Data to save.
    """

    with open(DATABASE_FILE, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)