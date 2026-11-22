# Урок 13.3. Инкапсуляция в Python task 1


class BankAccount:
    def __init__(self, balance):
        self.__balance = balance

    def deposit(self, amount):
        self.__balance += amount

    def show_balance(self):
        print("Баланс:", self.__balance)\

 
account = BankAccount(5000)

account.deposit(2000)


account.show_balance()









# Урок 13.3. Инкапсуляция в Python task 2


class BankAccount:
    def __init__(self, balance):
        self.__balance = balance

    def deposit(self, amount):
        self.__balance += amount

    def show_balance(self):
        print("Баланс:", self.__balance)

    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
        else:
            print("Недостаточно средств")

           

account = BankAccount(5000)
account.withdraw(2000)
account.show_balance()




            
# Урок 13.3. Инкапсуляция в Python task 3

class User:
    def __init__(self, name, password, email):       
        self.name = name
        self.__password = password
        self.__email = email

    def show_name(self):
        print("Имя: ", self.name)
        print("Электронная почта", self.__email)


    def change_password(self, old_password, new_password):
        if old_password == self.__password:
            self.__password = new_password
        else:
            print("Неверный старый пароль")  

    def check_password(self, password):
        if password == self.__password:
            print("Пароль верный")
        else:
            print("Пароль неверный")

User1 = User ("Алексей", "python123", "alex1999@gmail.com")  


User1.change_password("python123", "newpass456")

User1.check_password("newpass456")
User1.check_password("python123")

User1.show_name()