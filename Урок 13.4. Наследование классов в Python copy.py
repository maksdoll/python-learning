# Урок 13.4. Наследование классов в Python task №1

class Employee:
    def work(self):
         print("Сотрудник работает")

class Programmer(Employee):
     def write_code(self):
        print("Программист пишет код")


programmer = Programmer()

programmer.work()
programmer.write_code()


# Урок 13.4. Наследование классов в Python task №2

class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

class Programmer(Employee):
    def __init__(self, name, salary, language):
        super().__init__(name, salary)
        self.language = language

    def show_info(self):
        print("Имя:", self.name)
        print("Зарплата:", self.salary)
        print("Язык программирования:", self.language)
 
programmer1 = Programmer ("Алексей",100000, "Python")

programmer1.show_info()


# Урок 13.4. Наследование классов в Python task №3

class Vehicle:
    def move(self):
        print("Транспортное средство движется")

class Car(Vehicle):
    def move(self):
       print("Автомобиль едет по дороге") 

car = Car()
vehicle = Vehicle()

car.move()
vehicle.move()


# Урок 13.5. Полиморфизм в Python task №4

class Developer:
    def work(self):
        print("Разработчик пишет код") 

class Designer:
    def work(self):
        print("Дизайнер создаёт дизайн") 

class Tester: 
    def work(self):
        print("Тестировщик проверяет программу")

developer = Developer()
designer = Designer()
tester = Tester()
workers = [developer, designer, tester]
for worker in workers:
      worker.work()


