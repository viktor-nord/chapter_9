class Restaurant:
    def __init__(self, name, type):
        self.name = name
        self.type = type
    
    def describe_restaurant(self):
        print(f"the name is: {self.name}")
        print(f"the type is: {self.type}")
    
    def open_restaurant(self):
        print('the restaurant is open')

res = Restaurant('pinko', 'mexican')
res.describe_restaurant()
res.open_restaurant()

res2 = Restaurant('fusi', 'pizza')
res3 = Restaurant('musi', 'sandwich')

res2.describe_restaurant()
res3.describe_restaurant()