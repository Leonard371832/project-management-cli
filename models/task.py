
class Task: 
    """A task inside a project."""

    id_counter = 1
    VALID_STATUSES = ("Pending", "In Progress", "Complete")

    def __init__(self, title, project_id, assigned_to="Unassigned", status="Pending", contributors=None, task_id=None):
        self.title = title 
        self.project_id = project_id
        self.assigned_to = assigned_to.strip() if assigned_to else "Unassigned"
        self.status = status
        self.contributors = list(contributors) if contributors else []
        if self.assigned_to != "Unassigned" and self.assigned_to not in self.contributors:
            self.contributors.append(self.assigned_to)

        if task_id is not None: 
            self.id = task_id 
            if task_id >= Task.id_counter: 
                Task.id_counter = task_id + 1

        else: 
            self.id = Task.id_counter
            Task.id_counter += 1

    @property 
    def title(self):
        return self._title

    @title.setter
    def title(self, value):
        if not value or not value.strip():
            raise ValueError("Task title cannot be empty.")
        self._title = value.strip()

    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, value):
        cleaned = value.strip().title()
        if cleaned not in self.VALID_STATUSES:
            raise ValueError(f"Status must be one of: {', '.join(self.VALID_STATUSES)}")
        self._status = cleaned

    def mark_complete(self):
        """Mark this task as Complete."""
        self.status = "Complete"

    def add_contributor(self, name):
        """Add a contributor to this task."""
        cleaned = name.strip() 
        if cleaned and cleaned not in self.contributors:
            self.contributors.append(cleaned)

    def to_dict(self):
        """Convert task to a dictionary to save in JSON.""" 
        return {
            "id": self.id,
            "title": self.title,
            "project_id": self.project_id,
            "assigned_to": self.assigned_to,
            "status": self.status,
            "contributors": self.contributors,
        }      

    @classmethod
    def from_dict(cls, data):
        """Build a Task object from a dictionary."""
        return cls(
            data["title"],
            data["project_id"],
            data.get("assigned_to", "Unassigned"),
            data.get("status", "Pending"),
            data.get("contibutotors", []),
            data["id"],
        )

    @classmethod
    def reset_counter(cls):
        """Reset ID counter for testing."""
        cls.id_counter = 1

    def __str__(self):
        return f"[{self.id}] {self.title} - {self.status} (Assigned: {self.assigned_to})"

    def __repr__(self):
        return f"Task(id={self.id}, title='{self.title}', status='{self.status}')"

    
    

        



























        