class User:
    def __init__(self, first_name, last_name, status, type='standard'):
        self.first_name = first_name
        self.last_name = last_name
        self.status = status
        self.type = type 
            
    def describe_user(self):
        print(f"{self.first_name.title()} {self.last_name.title()} is a {self.type} user and is {self.status}")
    
    def greet_user(self):
        print(f"Hello {self.first_name.title()} {self.last_name.title()}")

user = User('viktor', 'karlsson', 'online', 'admin')
user2 = User('bob', 'burger', 'offline')
user.describe_user()
user2.describe_user()
user.greet_user()
user2.greet_user()