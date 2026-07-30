class BankAccount:
    bank_name = 'Центральный банк'
    total_accounts = 0
    def __init__(self, owner: str, balance=0) -> None:
        self.owner = owner
        self.balance = balance
        BankAccount.total_accounts += 1

    def deposit(self, amount: int) -> None:
        self.balance += amount
        print(f'Внесено {amount}. Баланс: {self.balance}')


    def withdraw(self, amount: int) -> None:
        if amount <= self.balance:
            self.balance -= amount
        else:
            print('Недостаточно средств')

acc1 = BankAccount('Алексей', 100)
acc2 = BankAccount('Мария', 50)

acc1.deposit(30)
acc2.withdraw(70)

print(BankAccount.total_accounts)
print(acc1.bank_name, acc2.bank_name)
