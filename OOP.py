class Product:
    def __init__(self, name: str, price: float, discount=0):
        self._name = name
        self._price = price
        self._discount = discount

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, name):
        if not name:  # если пустая строка
            raise ValueError("Имя не может быть пустым")
        self._name = name

    @name.deleter
    def name(self):
        raise AttributeError("Нельзя удалить имя товара")

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, price):
        if price < 0:
            raise ValueError("Цена не может быть отрицательной")
        self._price = price

    @price.deleter
    def price(self):
        raise AttributeError("Нельзя удалить цену товара")

    @property
    def discount(self):
        return self._discount

    @discount.setter
    def discount(self, discount):
        if not (0 <= discount <= 100):
            raise ValueError("Скидка должна быть от 0 до 100")
        self._discount = discount

    @discount.deleter
    def discount(self):
        self._discount = 0

    @property
    def final_price(self):
        return self._price * (1 - self._discount / 100)

    def apply_discount(self, percent):
        setattr(self, 'discount', percent)

    def get_info(self):
        return f"{getattr(self, 'name')}, {getattr(self, 'final_price')}"


# Проверка
p = Product("Ноутбук", 50000, 10)
p.apply_discount(20)
print(p.get_info())  # Ноутбук, 48000.0