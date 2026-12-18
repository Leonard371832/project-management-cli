
from utils.storage import load_data, save_data
from utils.validators import parse_due_date
from models.project import Project
from models.task import Task
from models.user import User

def test_save_and_load_data(tmp_path):
    db_file = tmp_path / "test_db.json"
    user = User("Alex", "alex@example.com", user_id=1)
    project = Project("Demo", owner_id=1, due_date="2026-12-31", project_id=1)
    task = Task("Test IO", project_id=1, assigned_to="Alex", task_id=1)


    save_data([user], [project], [task], filepath=db_file)
    users, projects, tasks = load_data(filepath=db_file)

    assert len(users) == 1
    assert users[0].name == "Alex"
    assert projects[0].title == "Demo"
    assert tasks[0].title == "Test IO"

def test_parse_due_date():
    assert parse_due_date("Dec 31 2026") == "2026-12-31"
    assert parse_due_date("") == ""
    















