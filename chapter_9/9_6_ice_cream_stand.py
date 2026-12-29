class Restaurant:
    """Prints info about restaurants."""

    def __init__(self, restaurant_name, cuisine_type):
        """Initialize name and cuisine attributes."""
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type

    def describe_restaurant(self):
        """Prints name and cuisine."""
        print(f"{self.restaurant_name.title()} serves {self.cuisine_type.title()} ")

    def open_restaurant(self):
        """Prints a message indicating that the restaurant is open."""
        print(f"{self.restaurant_name.title()} is open.")

class IceCreamStand(Restaurant):
    """Represent an ice cream stand."""

    def __init__(self, restaurant_name, cuisine_type, flavors):
        """Initialize attributes of the parent class."""
        super().__init__(restaurant_name, cuisine_type)
        self.flavors = flavors
    
    def display_flavors(self):
        """Prints the available ice cream flavors."""
        print("Available flavors:")
        for flavor in self.flavors:
            print(f"-{flavor}")


ice_cream_stand = IceCreamStand("daily scoop", "ice cream", ["vanilla", "chocolate", "strawberry", "chris"])
ice_cream_stand.display_flavors()
ice_cream_stand.describe_restaurant()
ice_cream_stand.open_restaurant()


