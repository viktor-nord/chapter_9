from user_class import User
from admin_class import Admin

user = User('viktor', 'karlsson', 'online')
user2 = User('bob', 'burger', 'offline')

user.describe_user()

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