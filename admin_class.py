from user_class import User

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
    

