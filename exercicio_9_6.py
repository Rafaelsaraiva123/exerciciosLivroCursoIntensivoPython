"This code makes a restaurant that is a ice cream shop"

class Restaurant:
    """This class makes a simple restaurant"""
    def __init__(self, restaurant_name, cuisine_type):
        """Initiate a restaurant"""
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type
        self.number_served = 0

    def describe_restaurant(self):
        """Describe the restaurant"""
        print(f"The {self.restaurant_name} is a restaurant" + 
              f" with {self.cuisine_type} type of cuisine.")
        print(f"This restaurant served {self.number_served} of people")
        
    def open_restaurant(self):
        """Print a message that the restaurant is open"""
        print(f"The {self.restaurant_name} is open")

    def set_number_served(self, people_served):
        """Show how many people are served"""
        self.number_served += people_served
        print(f"This restaurant served {self.number_served} of people")

class IceCreamStand(Restaurant):
    """Makes a ice cream shop"""
    def __init__(self, restaurant_name, cuisine_type, flavors):
        super().__init__(restaurant_name, cuisine_type)
        self.flavors = flavors
    
    def listFlavors(self):
        print(f"The flavors are {self.flavors}")

ice_cream_shop = IceCreamStand('Ice cream shoe', "Ice cream", "['chocolate', 'strawberry', 'grappe']")
ice_cream_shop.listFlavors()
