from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

    @abstractmethod
    def perimetr(self) -> float:
        pass


    def info(self):
        print(f'Фигура: {self.__class__.__name__}, площадь: {self.area()}, периметр: {self.perimetr()}')


class Rectangle(Shape):
    def __init__(self, width, height) -> None:
        self.width = width
        self.height = height


    def area(self):
        return self.width * self.height


    def perimetr(self) -> float:
        return 2 * (self.width + self.height)


class Circle(Shape):
    def __init__(self, radius) -> None:
        self.radius = radius

    def area(self):
        return 3.14159 * self.radius ** 2

    def perimetr(self):
        return 2 * 3.14159 * self.radius


rect = Rectangle(10, 5)
circle = Circle(7)

rect.info()
circle.info()

figures = [rect, circle]
for figure in figures:
    figure.info()
