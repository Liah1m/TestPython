class Flyable:
    def fly(self):
         print('Я лечу!')

class Swimmable:
    def swim(self):
        print('Я плыву!')

class Animal:
    def __init__(self, name: str) -> None:
        self.name = name

    def eat(self):
        print(f'{self.name} ест')


class Duck(Animal, Flyable, Swimmable):
    def __init__(self, name: str) -> None:
        super().__init__(name)

    def fly(self):
        print(f'Утка {self.name} летит!')

    def quack(self):
        print('Кря-кря!')


class Penguin(Animal, Swimmable):
    def __init__(self, name: str) -> None:
        super().__init__(name)

    def walk(self):
        print(f'Пингвин {self.name} ходит вразвалочку')


duck = Duck("Кряк")


duck.fly()
duck.swim()
duck.eat()
duck.quack()

penguin = Penguin('Пиня')


penguin.swim()
penguin.eat()
penguin.walk()

print(Duck.__mro__)
print(Penguin.__mro__)
