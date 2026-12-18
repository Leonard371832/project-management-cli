
class Project: 
    """A project owned by a user."""

    id_counter = 1

    def __init__(self, title, owner_id, description="", due_date="", project_id=None):
        self.title = title
        self.owner_id = owner_id
        self.description = description.strip() 
        self.due_date = due_date.strip()
        self.task_ids = []

        if project_id is not None:
            self.id = project_id
            if project_id >= Project.id_counter:
                Project.id_counter = project_id + 1

        else: 
            self.id = Project.id_counter
            Project.id_counter += 1

    @property 
    def title(self):
        return self._title

    @title.setter
    def title(self, value):
        if not value or not value.strip():
            raise ValueError("Project title cannot be empty.")
        self._title = value.strip()

    def add_task(self, task_id):
        """Link a task ID to this project."""
        if task_id not in self.task_ids:
            self.task_ids.append(task_id)

    def to_dict(self):
        """Convert project to a dictionary for JSON saving."""
        return {
            "id": self.id,
            "title": self.title,
            "owner_id": self.owner_id,
            "description": self.description,
            "due_date": self.due_date,
            "task_ids": self.task_ids,
        }

    @classmethod 
    def from_dict(cls, data):
        """Build a Project object from a dictionary."""
        project = cls(
            data["title"],
            data["owner_id"],
            data.get("description", ""),
            data.get("due_date", ""),
            data["id"],                     
        )
        project.task_ids = data.get("task_ids", [])
        return project

    @classmethod
    def reset_counter(cls):
        """Return ID counter for testing."""
        cls.id_counter = 1

    def __str__(self):
        return f"[{self.id}] {self.title} - Due: {self.due_date or 'None'} ({len(self.task_ids)} task(s))"

    def __repr__(self):
        return f"Project(id={self.id}, title='{self.title}', owner_id={self.owner_id})"
    


    
































