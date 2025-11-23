"""Create an user"""
class User:
    """Create an user"""
    def __init__(self, first_name, last_name):
        self.first_name = first_name
        self.last_name = last_name

    def describe_user(self):
        """Descibre some infos about the user"""
        print(f"The user first name is {self.first_name} and the last name is {self.last_name}")

    def greet_user(self):
        """Say hello to the user"""
        print(f"Hello {self.first_name} {self.last_name}")