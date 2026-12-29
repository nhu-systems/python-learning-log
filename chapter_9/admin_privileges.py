"""Classes for admin users and their privileges."""

from user import User

class Privileges:
    """Store and display admin privileges."""

    def __init__(self, privileges):
        """Initialize the privilege attributes."""
        self.privileges = privileges
    
    def show_privileges(self):
        """Displays the privileges of the admin."""
        print("Admin privileges:")
        for privilege in self.privileges:
            print(f"- {privilege}")

class Admin(User):
    """Represents an admin user."""

    def __init__(self, first_name, last_name, location, field, privileges):
        """Initialize attributes of the parent class."""
        super().__init__(first_name, last_name, location, field)
        self.privileges = Privileges(privileges)