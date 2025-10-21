class User:
    def __init__(self, first_name, last_name, status):
        self.first_name = first_name
        self.last_name = last_name
        self.status = status
        self.type = type 
        self.login_attempts = 0
            
    def describe_user(self):
        f = self.first_name.title()
        l = self.last_name.title()
        t = self.type
        s = self.status
        print(f"{f} {l} is a {t} user and is {s}")
    
    def greet_user(self):
        print(f"Hello {self.first_name.title()} {self.last_name.title()}")

    def increment_login_attempts(self):
        self.login_attempts +=1

    def reset_login_attempts(self):
        self.login_attempts = 0

class Privileges:
    def __init__(self):
        self.privileges = ['add post', 'delete post', 'ban user']
    
    def show_privileges(self):
        print('You can: ')
        for privilege in self.privileges:
            print(privilege)

class Admin(User):
    def __init__(self, first_name, last_name, status):
        super().__init__(first_name, last_name, status)
        self.privileges = Privileges()
    



user = User('viktor', 'karlsson', 'online')
user2 = User('bob', 'burger', 'offline')

print(user.login_attempts)
for x in range(5):
    user.increment_login_attempts()
print(user.login_attempts)
user.reset_login_attempts()
print(user.login_attempts)

print('-------')

my_admin = Admin('sven', 'svensson', 'online')
#my_admin.show_privileges()
my_admin.privileges.show_privileges()