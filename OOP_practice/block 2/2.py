class BankAccount:
    def __init__(self, balance=0):
        self._balance = balance


    @property
    def balance(self):
        return self._balance


    @balance.setter
    def balance(self, value):
        if value < 0:
            raise ValueError
        self._balance = value


    @balance.deleter
    def balance(self):
        raise AttributeError('Нельзя удалить баланс счета!')

acc = BankAccount(100)
print(acc.balance)
del acc.balance
