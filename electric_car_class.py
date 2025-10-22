from car_class import Car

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
