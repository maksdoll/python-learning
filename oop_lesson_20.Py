# Lesson 13.1 task 1

class Car:
    def __init__(self, brand, model,year):
        self.brand = brand
        self.model = model
        self.year = year

    def show_info(self):
        print("Марка: ", self.brand)
        print("Модель: ", self.model)
        print("Год выпуска: ", self.year)

Car1 = Car ("BMW", "X5", 2022)
Car2 = Car ("Toyota","Camry", 2020)


Car1.show_info()
Car2.show_info()













    # Lesson 13.1 task 2


class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def deposit(self,amount):
        self.balance += amount
       
    def show_balance(self):
        print("Ваш баланс: ", self.balance)

account = BankAccount("Иван", 1000)

account.deposit(500)

account.show_balance()



# Отлично! 🎉 Теперь код написан правильно. Ты исправил все основные ошибки с классами и отступами.

#Твой результат:
#Ваш баланс: 1500


#Разберём, что происходит:
#1. BankAccount("Иван", 1000) — создаёт банковский счёт.
#2. self.owner = owner — сохраняет имя владельца.
#3. self.balance = balance — сохраняет начальный баланс 1000.
#4. account.deposit(500) — вызывает пополнение счёта на 500 рублей.
#5. self.balance += amount — прибавляет 500 к балансу.
#6. account.show_balance() — выводит новый баланс.
#Ты освоил основу классов и объектов: создание объекта, хранение данных и методы.


    # Lesson 13.1 task 3

        
class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
        else:
            print("Недостаточно средств")
        
        
            

       
    def show_balance(self):
        print("Ваш баланс: ", self.balance)
        
account = BankAccount("Иван", 1000)

account.withdraw(300)
account.show_balance()  






# Lesson 13.1 task 4

#Создай класс Employee.

#Атрибуты:
#- имя;
#- возраст;
#- зарплата.
#Методы:
#- show_info() — вывод информации;
#- increase_salary(amount) — увеличение зарплаты.
#Создай двух сотрудников. Одному увеличь зарплату на 20 000 рублей.


class Employees:
    def __init__(self, name, age, salary):
        self.name = name
        self.age = age
        self.salary = salary

    def show_info(self):
        print("Имя: ", self.name)
        print("Возраст: ", self.age)
        print("Зарплата: ", self.salary)

    def increase_salary(self, amount):
        self.salary += amount

Employee = Employees ("Алексей", 27, 100000)   
Employee1 = Employees ("Андрей", 35, 150000)

Employee.increase_salary(15000)
Employee1.increase_salary(20000)


Employee.show_info()
Employee1.show_info()