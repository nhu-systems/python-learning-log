class User:
    """Prints info about a user."""

    def __init__(self, first_name, last_name, location, field):
        """Initializes first and last names and other information about the user."""
        self.first_name = first_name
        self.last_name = last_name
        self.location = location
        self.field = field
        self.login_attempts = 0

    def describe_user(self):
        """Prints a summary of the user's information."""
        print(f"First name: {self.first_name.title()}")
        print(f"Last name: {self.last_name.title()}")
        print(f"Location: {self.location.title()}")
        print(f"Field: {self.field.title()}")

    def greet_user(self):
        """Prints a personalized greeting to the user."""
        print(f"Hello {self.first_name.title()}!")

    def increment_login_attempts(self):
        """Increments the value of login_attempts by 1."""
        self.login_attempts += 1

    def reset_login_attempts(self):
        """Resets the value of login_attempts to 0."""
        self.login_attempts = 0 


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


    
admin = Admin('marie', 'curie', 'paris', 'science', ['can add post', 'can delete post', 'can ban user'])
admin.privileges.show_privileges()
admin.describe_user()
admin.greet_user()
