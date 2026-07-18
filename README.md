# Project Management CLI Tool

A command-line application built with **Python** that allows users to manage projects and tasks efficiently from the terminal.

This project demonstrates the use of **Object-Oriented Programming (OOP)**, **JSON data persistence**, **command-line interfaces (CLI)** using `argparse`, **Rich** for formatted terminal output, and **pytest** for unit testing.

---

# Project Overview

The Project Management CLI Tool enables users to:

- Create and manage users
- Create projects for users
- Add tasks to projects
- View users, projects, and tasks
- Mark tasks as completed
- Store all data permanently in a JSON database

The application is designed to provide a simple but practical project management system while demonstrating clean Python programming practices.

---

# Project Objectives

This project was developed to:

- Apply Object-Oriented Programming concepts
- Practice inheritance and encapsulation
- Build a command-line application using `argparse`
- Implement JSON data storage
- Display formatted tables using the Rich library
- Organize code into reusable Python modules
- Write unit tests using pytest
- Practice Git and GitHub workflows


Git and GitHub Workflow

The project follows a structured Git and GitHub workflow to maintain an organized development history:

Development is carried out using feature branches rather than making all changes directly on the main branch.
Changes are divided into logical features and committed regularly using meaningful commit messages.
Feature branches are pushed to GitHub for collaboration and review.
Pull Requests (PRs) are created to propose changes from feature branches into the main branch.
Pull Requests provide an opportunity to review and discuss changes before they are merged.
After approval and review, completed features are merged into the main branch.
Feature branches can be deleted after successful merging to maintain a clean repository.
The project maintains a clean and organized Git history that documents the development process.

# Features

## User Management

- Add a new user
- View all users

## Project Management

- Add a project to an existing user
- View all projects belonging to a user

## Task Management

- Add tasks to projects
- View all tasks in a project
- Mark tasks as completed

## Data Persistence

- Save all users, projects, and tasks to a JSON database
- Automatically load saved data when the application starts

## Rich Terminal Output

- Display users in formatted tables
- Display tasks in formatted tables

---
git log online(image-5.png)

# Technologies Used

- Python 3
- argparse
- JSON
- Rich
- pytest
- Pipenv
- Git
- GitHub

---

# Project Structure


![Project Structure](image-4.png)

```text
python-project-management-cli-tool/

├── data/
│   └── database.json
│
├── models/
│   ├── __init__.py
│   ├── person.py
│   ├── user.py
│   ├── project.py
│   └── task.py
│
├── tests/
│   ├── test_user.py
│   ├── test_project.py
│   └── test_task.py
│
├── utils/
│   ├── __init__.py
│   ├── display.py
│   └── file_handler.py
│
├── main.py
├── Pipfile
├── Pipfile.lock
├── pytest.ini
├── requirements.txt
└── README.md
```

---

# Object-Oriented Programming Concepts

This application demonstrates several important OOP principles.

## Classes

### Person

The parent class.

Stores:

- Name
- Email

---

### User

Inherits from the Person class.

Represents a user who owns projects.

---

### Project

Represents an individual project.

Stores:

- Title
- Description
- Due date
- Tasks

---

### Task

Represents an individual task.

Stores:

- Title
- Assigned user
- Status

---

# Inheritance

The User class inherits from the Person class.

```text
Person
   │
   ▼
 User
```

This reduces duplicate code and improves code reuse.

---

# Encapsulation

The Task class validates task titles using Python properties.

Example:

```python
@property
def title(self):
    return self._title

@title.setter
def title(self, value):
    if not value.strip():
        raise ValueError("Task title cannot be empty.")
    self._title = value
```

This prevents invalid task titles from being stored.

---

# Abstraction

Users interact only with the command-line interface.

They do not need to understand how data is stored internally.

---

# Data Storage

All application data is stored in:

```text
data/database.json
```

Example:

```json
{
  "users": [
    {
      "id": 1,
      "name": "Maurine",
      "email": "maurine@gmail.com",
      "projects": [
        {
          "id": 1,
          "title": "Python CLI Tool",
          "description": "Summative Lab",
          "due_date": "2026-07-20",
          "tasks": [
            {
              "id": 1,
              "title": "Write README",
              "assigned_to": "Maurine",
              "status": "Completed"
            }
          ]
        }
      ]
    }
  ]
}
```

---

# Installation

Clone the repository.

```bash
git clone https://github.com/123Mwanjira/python-project-management-cli-tool.git
```

Move into the project directory.

```bash
cd python-project-management-cli-tool
```

Install project dependencies.

```bash
pipenv install
```

Activate the virtual environment.

```bash
pipenv shell
```

---

# Available Commands

| Command | Description |
|----------|-------------|
| add-user | Add a new user |
| list-users | Display all users |
| add-project | Add a project to a user |
| list-projects | Display projects belonging to a user |
| add-task | Add a task to a project |
| list-tasks | Display tasks in a project |
| complete-task | Mark a task as completed |

---

# Usage

## Add a User

```bash
python3 main.py add-user \
--name "Maurine" \
--email "maurine@gmail.com"
```

---

## View Users

```bash
python3 main.py list-users

## List Users

![List Users Output](image-1.png)
```

---

## Add a Project

```bash
python3 main.py add-project \
--user-id 1 \
--title "Python CLI Tool" \
--description "Summative Lab" \
--due-date "2026-07-20"
```

---

## View Projects

```bash
python3 main.py list-projects --user-id 1
```

![Project Created Successfully](image-2.png)
---

## Add a Task

```bash
python3 main.py add-task \
--user-id 1 \
--project-id 1 \
--title "Write README" \
--assigned-to "Maurine"
```

---

## View Tasks

```bash
python3 main.py list-tasks \
--user-id 1 \
--project-id 1
```

---

## Complete a Task

```bash
python3 main.py complete-task \
--user-id 1 \
--project-id 1 \
--task-id 1
```

---

# Example Output

```text
## List Tasks

The command below displays all tasks for a selected project.

```bash
python3 main.py list-tasks \
--user-id 1 \
--project-id 1

## List Tasks

![List Tasks Output](image-3.png)



```

---

# Error Handling

The application validates user input and displays appropriate error messages when:

- A user cannot be found
- A project cannot be found
- A task cannot be found
- A task title is empty
- Required command-line arguments are missing

---

# Testing

This project includes unit tests for the core object-oriented components using **pytest**.

Activate the virtual environment.

```bash
pipenv shell
```

Run all tests.

```bash
pytest

![python Result](image-8.png)

Successful output:

```text
collected 10 items

tests/test_project.py ..
tests/test_task.py ...
tests/test_user.py ..

=================== 7 passed in 0.06s ===================
```

Verify that the project compiles successfully.

```bash
python3 -m py_compile main.py
python3 -m py_compile utils/display.py
```

---

# Results

The completed application successfully demonstrates:

- Object-Oriented Programming
- Inheritance
- Encapsulation
- Properties
- JSON data persistence
- Command-line interfaces using argparse
- Rich terminal tables
- Unit testing with pytest
- Git and GitHub version control

---

# Future Improvements

Possible future enhancements include:

- Edit users
- Delete users
- Edit projects
- Delete projects
- Edit tasks
- Delete tasks
- Task priorities
- Project categories
- Search functionality
- Due date reminders
- SQLite database integration
- User authentication

---

# Lessons Learned

This project strengthened my understanding of:

- Python programming
- Object-Oriented Programming
- Inheritance
- Encapsulation
- Properties
- JSON file handling
- Command-line interfaces
- Rich library
- Unit testing with pytest
- Git and GitHub workflow
- Branching and pull requests
- Writing clean, maintainable, and reusable code

---

# Author

**Maurine Gichuhi**

GitHub: https://github.com/123Mwanjira

