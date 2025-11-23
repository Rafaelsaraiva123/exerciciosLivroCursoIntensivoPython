class Restaurant:
    def __init__(self, restaurant_name, cuisine_type):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type

    def describe_restaurant(self):
        print(f"The {self.restaurant_name} is a restaurant" + 
              f" with {self.cuisine_type} type of cuisine")
        
    def open_restaurant(self):
        print(f"The {self.restaurant_name} is open")

    
cozinha_italiana = Restaurant('meu cantinho', 'italiana')
cozinha_italiana.describe_restaurant()
cozinha_italiana.open_restaurant()