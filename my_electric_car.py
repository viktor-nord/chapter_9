from electric_car_class import ElectricCar as ec

my_car = ec('volvo', 'eco 504', 2020)
print(my_car.get_descriptive_name())
my_car.battery.describe_battery()
my_car.battery.get_rage()