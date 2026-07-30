class Vehicle:
    total_vehicle = 0

    def __init__(self, brand, model) -> None:
        self.brand = brand
        self.model = model
        Vehicle.total_vehicle += 1

    def info(self):
        print(f'{self.brand} {self.model}')

    def start_engine(self):
        print('Двигатель запущен')


class Car(Vehicle):
    def __init__(self, brand, model, doors = 4) -> None:
        super().__init__(brand, model)
        self.doors = doors

    def info(self):
        print(f'Машина: {self.brand} {self.model}, {self.doors} двери')

    def honk(self):
        print('Бип-бип!')

class Bike(Vehicle):
    def __init__(self, brand, model, has_carrier = False) -> None:
        super().__init__(brand, model)
        self.has_carrier = has_carrier

    def info(self):
        print(f'Мотоцикл: {self.brand} {self.model}, багажник: {self.has_carrier}')

    def start_engine(self):
        print('Двигатель мотоцикла запущен!')


car = Car("Toyota", 'Camry', 4)
bike = Bike("Harley", "Davidson", True)

car.info()
car.start_engine()

bike.info()
bike.start_engine()

print(Vehicle.total_vehicle)

car.honk()
