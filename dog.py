class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def sit(self):
        print(f"{self.name} is sitting")

    def roll_over(self):
        print(f"{self.name} is rolling over")

my_dog = Dog('bob', 5)
print(my_dog)
print(my_dog.name)
my_dog.sit()
Dog('ben', 7).sit()