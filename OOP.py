'''class Student:
    university = 'MGU'

    def __init__(self, name: str, age: int):
        self.name = name
        self.age = age

    def info(self):
        print(f'Студент {self.name}, возраст: {self.age}.')

    @property
    def age(self):
        return self._age

    @age.setter
    def age(self, number):
        if number < 16:
            self._age = 16
        elif number > 60:
            self._age = 60
        else:
            self._age = number


user = Student('Мария', 18)
user.info()'''


"""class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self) -> str:
        return "Издает звук"


class Cat(Animal):
    def __init__(self, name: str, breed: str):
        super().__init__(name)
        self.breed = breed


    def speak(self) -> str:
        return 'Мяу!'


    def info(self):
        print(f'Кот {self.name}, порода: {self.breed}')

cat = Cat("Барсик", "Сиамский")
print(cat.speak())
cat.info()"""

'''from math import sqrt



class Vector2D:
    def __init__(self, x: float, y: float):
        self.x = x
        self.y = y

    def __str__(self) -> str:
        return f'({self.x}, {self.y})'

    def __add__(self, other):
        if isinstance(other, Vector2D):
            return Vector2D(self.x + other.x, self.y + other.y)
        raise TypeError('Можно складывать только векторы')


    def length(self):
        return sqrt((self.x)**2 + (self.y)**2)



v1 = Vector2D(3, 4)
v2 = Vector2D(1, 2)

v3 = v1 + v2

print(v1)        # → (3, 4)
print(v3)        # → (4, 6)
print(v1.length())  # → 5.0'''



class Engine:
    def __init__(self, horsepower: int):
        self.horsepower = horsepower
        self._is_running = False  # ← Инициализируем в __init__

    @property
    def is_running(self):  # ← Геттер только возвращает
        return self._is_running

    def start(self):  # ← Обычный метод, не сеттер!
        if not self._is_running:
            self._is_running = True
            print('Двигатель запущен')
        else:
            print('Двигатель уже работает')

    def stop(self):  # ← Обычный метод, не сеттер!
        if self._is_running:
            self._is_running = False
            print('Двигатель заглушен')
        else:
            print('Двигатель уже заглушен')


class Car:
    def __init__(self, brand: str, engine: Engine):
        self.brand = brand
        self.engine = engine  # ← Композиция

    def drive(self):
        if self.engine.is_running:  # ← Используем свойство (без _)
            print(f'Машина {self.brand} поехала!')
        else:
            print('Запустите двигатель!')


# Проверка
my_engine = Engine(150)
my_car = Car("Toyota", my_engine)

my_car.drive()        # → Запустите двигатель!
my_engine.start()     # → Двигатель запущен
my_car.drive()        # → Машина Toyota поехала!
my_engine.stop()      # → Двигатель заглушен
my_car.drive()        # → Запустите двигатель!
