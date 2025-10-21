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

class Battery:
    def __init__(self, size):
        self.size = size
    
    def describe_battery(self):
        print(f"this cas has a {self.size}-kWh battery")

    def get_rage(self):
        if self.size <= 40:
            range = 150
        else:
            range = 225
        print(f"can go {range} miles")
    
    def upgrade_battery(self):
        if self.size == 65:
            print('already upgraded')
        self.size = 65

class ElectricCar(Car):
    def __init__(self, make, model, year, battery_size=30):
        super().__init__(make, model, year)
        self.battery = Battery(battery_size)

        print(self.odometer_reading)
        super().increment_odometer(5)
        print(self.odometer_reading)

    def get_descriptive_name(self):
        return f"{self.year} {self.make} {self.model} {self.battery.size}-kWh".title()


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

print("-------")

my_electric_car = ElectricCar('bmw', 'v40', 2010)
print(my_electric_car.get_descriptive_name())
print(my_electric_car.get_descriptive_name())
my_electric_car.battery.describe_battery()
my_electric_car.battery.get_rage()

print("-------")

my_second_electric_car = ElectricCar('volvo', 'v75', 2030)
my_second_electric_car.battery.get_rage()
my_second_electric_car.battery.upgrade_battery()
my_second_electric_car.battery.get_rage()
my_second_electric_car.battery.upgrade_battery()
my_second_electric_car.battery.get_rage()

# page 173