from random import choice

my_list = [0,1,2,3,4,5,6,7,8,9,'a','b','c','d']
winner = []
my_ticket = [2, 5, 8, 'a']
active = True
count = 0

def run_lottery():
    my_list_copy = my_list[:]
    for x in range(4):
        val = choice(my_list_copy)
        my_list_copy.remove(val)
        winner.append(val)

def check_ticket():
    for val in my_ticket:
        if val not in winner:
            return False
    return True
    
while active:
    run_lottery()
    res = check_ticket()
    count += 1
    if res:
        print(f"You win after {count} tries")
        active = False
    else:
        winner = []