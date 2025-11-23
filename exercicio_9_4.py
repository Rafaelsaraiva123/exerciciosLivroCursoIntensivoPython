class Restaurant:
    def __init__(self, restaurant_name, cuisine_type):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type
        self.number_served = 0

    def describe_restaurant(self):
        print(f"The {self.restaurant_name} is a restaurant" + 
              f" with {self.cuisine_type} type of cuisine.")
        print(f"This restaurant served {self.number_served} of people")
        
    def open_restaurant(self):
        print(f"The {self.restaurant_name} is open")

    def set_number_served(self, people_served):
        self.number_served += people_served
        print(f"This restaurant served {self.number_served} of people")
    
cozinha_italiana = Restaurant('meu cantinho', 'italiana')
cozinha_italiana.describe_restaurant()
cozinha_italiana.open_restaurant()
cozinha_italiana.set_number_served(10)
