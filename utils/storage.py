
import json
import logging 
from pathlib import Path

from models.project import Project
from models.task import Task
from models.user import User

logger = logging.getLogger(__name__)
DEFAULT_DB_PATH = Path("data/db.json")

def load_data(filepath=DEFAULT_DB_PATH):
    """Loa users, projects, and tasks from a JSON file."""
    if not filepath.exists():
        logger.info("Data file not found; starting empty. ")
        return [], [], []

    try:
        text = filepath.read_text(encoding="utf-8")
        if not text.strip():
            return [], [], []
        data = json.loads(text)
      
    except json.JSONDecodeError as error:
        logger.error("Bad JSON in data file: %s", error)
        raise ValueError(f"Corrupted data file at {filepath}: {error}")
    except OSError as error:
        logger.error("Could not read file: %s", error)
        raise RuntimeError(f"File read error at {filepath}: {error} ")

    users = [User.from_dict(item) for item in data.get("users", [])]
    projects = [Project.from_dict(item) for item in data.get("projects", [])] 
    tasks = [Task.from_dict(item) for item in data.get("tasks", [])]
    return users, projects, tasks

def save_data(users, projects, tasks, filepath=DEFAULT_DB_PATH):
    """Save users, projects, and tasks to a JSON file."""
    data = {
        "users": [u.to_dict() for u in users],
        "projects": [p.to_dict() for p in projects],
        "tasks": [t.to_dict() for t in tasks],
    }

    try: 
        filepath.parent.mkdir(parents=True, exist_ok=True)
        filepath.write_text(json.dumps(data, indent=2), encoding="utf-8")
    except OSError as error:
        logger.error("CVould not save file: %s", error)
        raise RuntimeError(f"File write error at {filepath}: {error}")


