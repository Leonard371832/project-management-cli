
from models.person import Person

class User(Person):
    """A user who can own projects."""

    id_counter = 1

    def __init__(self, name, email, user_id=None):
        super().__init__(name, email)
        if user_id is not None:
            self.id = user_id
            if user_id >= User.id_counter:
                User.id_counter = user_id + 1

        else:
            self.id = User.id_counter
            User.id_counter += 1
        self.project_ids = []

    def add_project(self, project_id):
        """Link a project ID to this user."""

        if project_id not in self.project_ids:
            self.project_ids.append(project_id)

    def to_dict(self):
        """Convert user to a dictionary to save in JSON. """

        return {
            "id": self.id,
            "name": self.name,
            "email": self.email,
            "project_ids": self.project_ids,
        }

    @classmethod
    def from_dict(cls, data):
        """Build a User object from a dictionary."""

        user = cls(data["name"], data["email"], data["id"])
        user.project_ids = data.get("project_ids", [])
        return user

    @classmethod
    def reset_counter(cls):
        """Reset ID counter for testing."""
        cls.id_counter = 1

    def __str__(self):
        return f"[{self.id}] {self.name} ({self.email}) - {len(self.project_ids)} project(s)"
    



    









