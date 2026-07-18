import pytest

from models.task import Task


def test_create_task():
    """Test task creation."""
    task = Task("Write README", "Maurine")

    assert task.title == "Write README"
    assert task.assigned_to == "Maurine"
    assert task.status == "Pending"


def test_mark_complete():
    """Task status should change to Completed."""
    task = Task("Write README", "Maurine")

    task.mark_complete()

    assert task.status == "Completed"


def test_empty_title():
    """Empty task titles should raise ValueError."""
    with pytest.raises(ValueError):
        Task("", "Maurine")