class User:
    def __init__(self, first_name, last_name, status):
        self.first_name = first_name
        self.last_name = last_name
        self.status = status
        self.login_attempts = 0
            
    def describe_user(self):
        f = self.first_name.title()
        l = self.last_name.title()
        s = self.status
        print(f"{f} {l} is {s}")
    
    def greet_user(self):
        print(f"Hello {self.first_name.title()} {self.last_name.title()}")

    def increment_login_attempts(self):
        self.login_attempts +=1

    def reset_login_attempts(self):
        self.login_attempts = 0

