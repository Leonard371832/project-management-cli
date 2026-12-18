
class Person: 
    """ A person in the system """

    def __init__(self, name, email ):
        self.name = name
        self.email = email

    @property 
    def name(self):
        """Returns the person's full name"""
        return self._name

    @name.setter
    def name(self, value):
        """Validating and setting the person's name"""
        if not value or not value.strip():
            raise ValueError("Name cannot be empty.")
        self._name = value.strip() 

    @property
    def email(self):
        """Return the person's email address."""
        return self._email

    @email.setter
    def email(self, value):
        """Validate and set the person's email address"""
        cleaned = value.strip().lower()
        if "@" not in cleaned or "." not in cleaned:
            raise ValueError("Invalid email address.")
        self._email = cleaned

    def __repr__(self):
        return f"{self.__class__.__name__} (name='{self.name}', email='{self.email}')"

















    