class Restaurant: 
    """A simple attempt to model a restaurant."""

    def __init__(self, restaurant_name, cuisine_type, number_served=0 ):
        """Initialize name and type attributes."""
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type
        self.number_served = number_served

    def describe_restaurant(self):
        """Simulate describe a restaurant in response to a command."""
        print(f"{self.restaurant_name} specializes in {self.cuisine_type}")
        
    def open_restaurant(self):
        """Simulate open a restaurant in response to a command."""
        print(f"Restaurant {self.restaurant_name} is now open!")
    
    def set_number_served(self, new_number):
        self.number_served = new_number
        print(f"Many customers who have been served are {self.number_served} ")
    
    def increment_number_served(self, additional):
        self.number_served +=additional
        print(f"number of customers increases {additional}, total now: {self.number_served} ")

#membuat instans bernama
restaurant = Restaurant('Cita Rasa Nusantara', 'Tradisional Indonesia')

print(f"Restaurant name is {restaurant.restaurant_name}")
print(f"Type restaurant is {restaurant.cuisine_type}")

restaurant.set_number_served(23)
restaurant.increment_number_served(10)

restaurant.describe_restaurant()
restaurant.open_restaurant()