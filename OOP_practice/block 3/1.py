class User:


    user_count = 0
    allowed_roles = ['admin', 'editor', 'viewer']

    def __init__(self, username: str, role = 'viewer') -> None:
        self.username = username
        self.role = role
        self.__class__.user_count += 1

    def greet(self):
        print(f'Привет, {self.username}! Твоя роль: {self.role}')


    @classmethod
    def create_admin(cls, username: str):
        return cls(username, 'admin')


    @staticmethod
    def is_valid_role(role: str):
        if role in User.allowed_roles:
            return True
        else:
            return False


user1 = User('Alice', 'admin')
user2 = User.create_admin('Bob')

print(User.user_count)

print(User.is_valid_role('admin'))
print(User.is_valid_role('guest'))
