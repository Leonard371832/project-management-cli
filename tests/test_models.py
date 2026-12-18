
import pytest

from models.project import Project 
from models.task import Task
from models.user import User

def setup_function():
    User.reset_counter()
    Project.reset_counter()
    Task.reset_counter()

def test_user_creation_and_project_link():
    user = User("Alex", "alex@example.com")
    assert user.id == 1
    assert user.email == "alex@example.com"
    user.add_project(10)
    assert user.project_ids == [10]

def test_invalid_email_raises_error():
    with pytest.raises(ValueError):
        User("Bad User", "not-an-email")

def test_project_and_task_relationships():
    project = Project("CLI Tool", owner_id=1, due_date="2026-12-31")
    task = Task("Write tests", project_id=project.id, assigned_to="Alex")
    project.add_task(task.id)
    assert task.id in project.task_ids
    assert task.status == "Pending"

def test_task_mark_complete_and_contributor():
    task = Task("Build CLI", project_id=1, assigned_to="Alex")
    task.add_contributor("Sam")
    task.mark_complete()
    assert task.status == "Complete"
    assert "Sam" in task.contributors
