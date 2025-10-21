class Car:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year
        self.odometer_reading = 0
    
    def get_descriptive_name(self):
        return f"{self.year} {self.make} {self.model}".title()

    def read_odometer(self):
        print(f'has driven {self.odometer_reading} miles')
    
    def update_odometer(self, val):
        if val >= self.odometer_reading:
            self.odometer_reading = val
        else:
            print('too low')
    
    def increment_odometer(self, miles):
        if miles > 0:
            self.odometer_reading += miles

my_car = Car('audi', 'a4', 2020)
print(my_car.get_descriptive_name())
my_car.read_odometer()
my_car.odometer_reading = 22
my_car.read_odometer()
my_car.update_odometer(3)
my_car.read_odometer()
my_car.update_odometer(33)
my_car.read_odometer()
my_car.increment_odometer(-1)
my_car.read_odometer()
my_car.increment_odometer(1)
my_car.read_odometer()
