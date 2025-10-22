class Restaurant:
    def __init__(self, name, type):
        self.name = name
        self.type = type
        self.number_served = 0
    
    def describe_restaurant(self):
        print(f"the name is: {self.name}")
        print(f"the type is: {self.type}")
        print(f"Number served: {self.number_served}")
    
    def open_restaurant(self):
        print('the restaurant is open')
    
    def set_number_served(self, amount):
        self.number_served = amount
    
    def increment_number_served(self, amount):
        self.number_served += amount