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

class IceCreamStand(Restaurant):
    def __init__(self, name, type, flavors):
        super().__init__(name, type)
        self.flavors = flavors
    
    def display_flavors(self):
        print('We have: ')
        for flavor in self.flavors:
            print(flavor)


res = Restaurant('pinko', 'mexican')
res2 = Restaurant('fusi', 'pizza')
res3 = Restaurant('musi', 'sandwich')

res.describe_restaurant()
res.open_restaurant()
res2.describe_restaurant()
res3.describe_restaurant()
res.number_served = 5
res.describe_restaurant()
res.set_number_served(10)
res.describe_restaurant()
res.increment_number_served(1)
res.describe_restaurant()

print('-----')

flavor_list = ['vanilla', 'chocolate', 'lime']
my_ice_cream_stand = IceCreamStand('nice ice', 'ice cream', flavor_list)
my_ice_cream_stand.display_flavors()