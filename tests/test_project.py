from models.project import Project


def test_create_project():
    """Test project creation."""
    project = Project(
        "Python CLI Tool",
        "Summative Lab",
        "2026-07-20"
    )

    assert project.title == "Python CLI Tool"
    assert project.description == "Summative Lab"
    assert project.due_date == "2026-07-20"


def test_project_starts_with_no_tasks():
    """New projects should start with an empty task list."""
    project = Project(
        "Website",
        "Build company website",
        "2026-08-01"
    )

    assert project.tasks == []