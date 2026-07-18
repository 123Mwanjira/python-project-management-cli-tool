import argparse

from models.user import User
from models.project import Project
from models.task import Task
from utils.file_handler import load_data, save_data
from utils.display import display_users, display_tasks


def add_user(args):
    """
    Add a new user to the system.
    """
    data = load_data()

    user = User(args.name, args.email)

    data["users"].append({
        "id": user.id,
        "name": user.name,
        "email": user.email,
        "projects": []
    })

    save_data(data)

    print(f"User '{user.name}' added successfully!")


def list_users(args):
    """
    Display all users.
    """
    data = load_data()

    if not data["users"]:
        print("No users found.")
        return

    display_users(data["users"])


def add_project(args):
    """
    Add a project to an existing user.
    """
    data = load_data()

    for user in data["users"]:
        if user["id"] == args.user_id:

            project = Project(
                args.title,
                args.description,
                args.due_date
            )

            user["projects"].append(project.to_dict())

            save_data(data)

            print(f"Project '{project.title}' added successfully!")
            return

    print("User not found.")


def list_projects(args):
    """
    Display all projects for a specific user.
    """
    data = load_data()

    for user in data["users"]:
        if user["id"] == args.user_id:

            if not user["projects"]:
                print("No projects found.")
                return

            print(f"\nProjects for {user['name']}")
            print("-" * 50)

            for project in user["projects"]:
                print(
                    f"ID: {project['id']} | "
                    f"Title: {project['title']} | "
                    f"Due Date: {project['due_date']}"
                )

            return

    print("User not found.")


def add_task(args):
    """
    Add a task to a project.
    """
    data = load_data()

    for user in data["users"]:
        if user["id"] == args.user_id:

            for project in user["projects"]:
                if project["id"] == args.project_id:

                    task = Task(
                        args.title,
                        args.assigned_to
                    )

                    project["tasks"].append(task.to_dict())

                    save_data(data)

                    print(f"Task '{task.title}' added successfully!")
                    return

            print("Project not found.")
            return


def list_tasks(args):
    """
    Display all tasks for a project.
    """
    data = load_data()

    for user in data["users"]:
        if user["id"] == args.user_id:

            for project in user["projects"]:
                if project["id"] == args.project_id:

                    if not project["tasks"]:
                        print("No tasks found.")
                        return

                    display_tasks(project["tasks"])
                    return

            print("Project not found.")
            return
    
def complete_task(args):
    """
    Mark a task as completed.
    """
    data = load_data()

    for user in data["users"]:
        if user["id"] == args.user_id:

            for project in user["projects"]:
                if project["id"] == args.project_id:

                    for task in project["tasks"]:
                        if task["id"] == args.task_id:
                            task["status"] = "Completed"

                            save_data(data)

                            print("Task marked as completed!")
                            return

                    print("Task not found.")
                    return

            print("Project not found.")
            return

    print("User not found.")

def main():
    """
    Main entry point for the CLI application.
    """
    parser = argparse.ArgumentParser(
        description="Project Management CLI Tool"
    )

    subparsers = parser.add_subparsers(dest="command")

    # -----------------------
    # add-user
    # -----------------------
    add_user_parser = subparsers.add_parser(
        "add-user",
        help="Add a new user"
    )

    add_user_parser.add_argument(
        "--name",
        required=True,
        help="User name"
    )

    add_user_parser.add_argument(
        "--email",
        required=True,
        help="User email"
    )

    add_user_parser.set_defaults(func=add_user)

    # -----------------------
    # list-users
    # -----------------------
    list_users_parser = subparsers.add_parser(
        "list-users",
        help="Display all users"
    )

    list_users_parser.set_defaults(func=list_users)

    # -----------------------
    # add-project
    # -----------------------
    add_project_parser = subparsers.add_parser(
        "add-project",
        help="Add a project to a user"
    )

    add_project_parser.add_argument(
        "--user-id",
        type=int,
        required=True,
        help="ID of the user"
    )

    add_project_parser.add_argument(
        "--title",
        required=True,
        help="Project title"
    )

    add_project_parser.add_argument(
        "--description",
        required=True,
        help="Project description"
    )

    add_project_parser.add_argument(
        "--due-date",
        required=True,
        help="Due date (YYYY-MM-DD)"
    )

    add_project_parser.set_defaults(func=add_project)

    # -----------------------
    # list-projects
    # -----------------------
    list_projects_parser = subparsers.add_parser(
        "list-projects",
        help="Display all projects for a user"
    )

    list_projects_parser.add_argument(
        "--user-id",
        type=int,
        required=True,
        help="ID of the user"
    )

    list_projects_parser.set_defaults(func=list_projects)

    # -----------------------
    # add-task
    # -----------------------
    add_task_parser = subparsers.add_parser(
        "add-task",
        help="Add a task to a project"
    )

    add_task_parser.add_argument(
        "--user-id",
        type=int,
        required=True,
        help="User ID"
    )

    add_task_parser.add_argument(
        "--project-id",
        type=int,
        required=True,
        help="Project ID"
    )

    add_task_parser.add_argument(
        "--title",
        required=True,
        help="Task title"
    )

    add_task_parser.add_argument(
        "--assigned-to",
        default="",
        help="Person assigned to the task"
    )

    add_task_parser.set_defaults(func=add_task)

     # -----------------------
     # -----------------------
    # list-tasks
    # -----------------------
    list_tasks_parser = subparsers.add_parser(
        "list-tasks",
        help="Display all tasks in a project"
    )

    list_tasks_parser.add_argument(
        "--user-id",
        type=int,
        required=True,
        help="User ID"
    )

    list_tasks_parser.add_argument(
        "--project-id",
        type=int,
        required=True,
        help="Project ID"
    )

    list_tasks_parser.set_defaults(func=list_tasks)

        # -----------------------
    # complete-task
    # -----------------------
    complete_task_parser = subparsers.add_parser(
        "complete-task",
        help="Mark a task as completed"
    )

    complete_task_parser.add_argument(
        "--user-id",
        type=int,
        required=True,
        help="User ID"
    )

    complete_task_parser.add_argument(
        "--project-id",
        type=int,
        required=True,
        help="Project ID"
    )

    complete_task_parser.add_argument(
        "--task-id",
        type=int,
        required=True,
        help="Task ID"
    )

    complete_task_parser.set_defaults(func=complete_task)

    args = parser.parse_args()

    if hasattr(args, "func"):
        args.func(args)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()


