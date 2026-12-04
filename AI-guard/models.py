# Урок 13.3. Инкапсуляция в Python task 1


class BankAccount:
    def __init__(self, balance):
        self.__balance = balance

    def deposit(self, amount):
        self.__balance += amount

    def show_balance(self):
        print("Баланс:", self.__balance)

account = BankAccount(5000)

account.deposit(2000)


account.show_balance()