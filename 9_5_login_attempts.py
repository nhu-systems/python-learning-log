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

    
user_1 = User('albert', 'einstein', 'princeton', 'physics')
user_1.describe_user()
user_1.greet_user()
user_1.increment_login_attempts()
user_1.increment_login_attempts()
user_1.increment_login_attempts()
print(user_1.login_attempts)
user_1.reset_login_attempts()
print(user_1.login_attempts)

user_2 = User('patrick', 'collison', 'san fransisco', 'software')
user_2.describe_user()
user_2.greet_user()
user_2.increment_login_attempts()
user_2.increment_login_attempts()
print(user_2.login_attempts)
user_2.reset_login_attempts()
print(user_2.login_attempts)

user_3 = User('chris', 'norwood', 'johannesburg', 'event production')
user_3.describe_user()
user_3.greet_user()
user_3.increment_login_attempts()
user_3.increment_login_attempts()
user_3.increment_login_attempts()
user_3.increment_login_attempts()
user_3.increment_login_attempts()
print(user_3.login_attempts)
user_3.reset_login_attempts()
print(user_3.login_attempts)

