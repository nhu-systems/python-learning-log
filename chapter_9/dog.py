class Dog():
    """A simple attempt to model a dog."""

    def __init__(self, name, age):
        """Initialize name and age attributes."""
        self.name = name 
        self.age = age 

    def sit(self):
        """Simulate a dog sitting in response to a command."""
        print(f"{self.name.title()} is now sitting.") # if you don't put the curly braces. The f prefix is present, so Python parses it as an f-string, but finds no replacement fields, outputing the text verbatim.

    def roll_over(self):
        """Simulate a dog rolling over in response to a command."""
        print(f"{self.name.title()} rolled over.")

my_dog = Dog('willie', 6)
your_dog = Dog('lucy', 3)


print(f"My dog's name is {my_dog.name.title()}.")
print(f"My dog is {my_dog.age} years old.")
my_dog.sit()
my_dog.roll_over()

print(f"My dog's name is {your_dog.name.title()}.")
print(f"My dog is {your_dog.age} years old.")
your_dog.sit()
your_dog.roll_over()


# the Dog class we're using here is the one we just wrote in the previous example. we tell Pythot to create a dog whose name is wille and whose age is 6. When pythot reads this line, it calls the __init__() method in Dog with the arguments 'willie' and 6. This __init__() method creates an instance representing this particular dog and sets the name and age attributes using the values we provided. The __init__() method has no explicit return statement, but Python automatickally returns an instance representing this dog. We store that instance in the variable my_dog. the naming convention is helpful here: we can usually assume tha a capitalized name like Dog refers to a class, and a lowercase name like my_dog refers to a single instance created from a class. 

# accessing attributes: to access the attributes of an instance, you use dot notation. we access the value of my_dog's attribute name by writing: my_dog.name dot notation is used often in Python. This syntax demonstrates how python finds an attribute's value. Here Python looks at the instance my_dog and then finds the attribute name associated with my_dog. THis is the same attribute referred to as self.name in the class Dog. we use the same approach to work with the attribute age. In our first print statement, my_dog.name.title() makes 'willie', the value of my_dog's attribute, start with a capital letter. In the second print statement, str(my_dog.age) converts 6, the value of my_dog's age attribute, to a string. The output summary of what we know know about my_dog.

# calling methods; after we create and instance from the class Dog, we can use dot notatin to call any method defined in Dog. Let's make our dog sit and roll over. 
# To call a method, give the name of the instance (in this case, my_dog) and the method you want to call, separated by a dot. When python reads my_dog.sit(), it look for the method sit() in the class Dog and runs that code. Python interprets the line my_dog.roll_over() in the same way. Now Willie des what we tell him to do. 
# This syntax is quite useful. When attributes and methods have been appropriately descriptive names like name, age, sit(), roll_over(), we can easily infer what a block of code, even one we've never seen before, is supposed to do.

# Creating multiple instances: you can create as many instances from a class as you need. Let's create an second dog called your_dog.