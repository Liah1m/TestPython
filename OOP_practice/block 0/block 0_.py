class User:
    def __init__(self, username, is_admin=False):
        # Атрибуты называем ТАК ЖЕ, как параметры
        self.username = username
        self.is_admin = is_admin

    def greet(self):
        print(f'Привет, {self.username}!')

    def promote(self):
        self.is_admin = True
        print(f'{self.username} теперь администратор!')

# Создаем экземпляр
user1 = User("Alex")
user1.greet()    # -> Привет, Alex!
user1.promote()  # -> Alex теперь администратор!
