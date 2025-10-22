from random import randint

def roll_die(big=False):
    if big:
        return randint(1,20)
    return randint(1,6)

print('10-sided die')
for val in range(10):
    print(roll_die())

print('20-sided die')
for val in range(10):
    print(roll_die(True))