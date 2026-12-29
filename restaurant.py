class Restaurant:
    """Prints info about restaurants."""

    def __init__(self, restaurant_name, cuisine_type):
        """Initialize name and cuisine attributes."""
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type
        self.number_served = 0

    def describe_restaurant(self):
        """Prints name and cuisine."""
        print(f"{self.restaurant_name.title()} {self.cuisine_type.title()} ")

    def open_restaurant(self):
        """Prints a message indicating that the restaurant is open."""
        print(f"{self.restaurant_name.title()} is open.")

    def set_number_served(self,number_served):
        """Sets the number of customers that have been served."""
        self.number_served = number_served  

    def increment_number_served(self,additional_served):
        """Increments the number of customers served."""
        self.number_served += additional_served

