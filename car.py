from car_class import Car
from electric_car_class import ElectricCar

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
