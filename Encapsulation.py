# Encapsulation in python
class BankAccount:
    def __init__(self):
        self.__balance = 1000  # private variable

    def check_balance(self):
        return self.__balance

    def deposit(self, amount):
        self.__balance += amount

acc = BankAccount()

print(acc.check_balance())  # 1000

acc.deposit(500)

print(acc.check_balance())  # 1500