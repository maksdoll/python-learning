# Контрольная работа

class Employee:
        def __init__(self, name, salary, position, age):
            self.name = name
            self.__salary = salary
            self.position = position
            self.age = age

        def show_info(self):
            print("Имя", self.name)
            print("Зарплата: ", self.__salary)
            print("Должность: ", self.position)
            print("Возраст: ", self.age)

        def get_salary(self):
            return self.__salary

        def set_salary(self,new_salary):
            if new_salary > 0:
                self.__salary = new_salary
                print("Зарплата изменена")
            else:
                print("Зарплата отрицательная")


class Programmer(Employee):
        def __init__(self, name, salary, position, age, language):
            super().__init__(name, salary, position, age)
            self.language = language
        def work(self):    
            print("Программист пишет код", self.language )


class Designer(Employee):
        def __init__(self, name, salary, position, age, tool):
            super().__init__(name, salary, position, age)
            self.tool = tool
        def work(self):    
            print("Дизайнер создаёт макеты.")


programmer = Programmer( "Андрей", 100000 ,"Backend Developer", 27, "Python")
designer = Designer( "Миша", 110000 ,"Frontend Developer", 29, "Photoshop")

programmer.show_info()
programmer.work()

designer.show_info()
designer.work()   


Employee1 = Programmer ("Андрей",100000, "Backend Developer", 27, "Python")
Employee2 = Programmer ("Миша",110000, "Frontend Developer", 30, "Python")
Employee3 = Programmer ("Василий", 120000, "AI Developer", 32, "Python")
Employee4 = Designer ("Алексей", 130000, "Designer", 33, "Photoshop")
Employee5 = Designer ("Роман", 140000, "Designer", 35, "Photoshop")

employees = [Employee1, Employee2, Employee3, Employee4, Employee5]
for employee in employees:
    employee.show_info()
    employee.work()

for employee in employees:
    if employee.get_salary() > 100000:
        employee.show_info()

sorted_employee = sorted(
employees, 
key=lambda employee: employee.get_salary()
)
salaries = []
for employee in employees:
    salaries.append(employee.get_salary())
for employee in sorted_employee:
    print(employee.name, employee.get_salary())
        
print("Максимальная зарплата:", max(salaries))
print("Минимальная зарплата:", min(salaries))
a = sum(salaries) / len(salaries)
print("Средняя зарплата: ", a)

 
class Company:
    def __init__(self, employees):
        self.employees = employees      
        
    def show_all_employees(self):
        for employee in self.employees:
            employee.show_info()
    def find_employee(self, name):
        found = False

        
        for employee in self.employees:
           if employee.name == name:
                employee.show_info()
                found = True



        if not found:
            print("Сотрудник не найден")


    def change_employee_salary(self, name):
        found = False


        for employee in self.employees:
                if employee.name == name:
                    found = True
        
        
        


                    try:
                        new_salary = int(input("Введите новую зарплату: "))
                        employee.set_salary(new_salary)
                    except ValueError:
                        print("Ошибка! Нужно вводить число.")
        if not found:
            print("Сотрудник не найден")



        

company = Company(employees)
company.change_employee_salary("Андрей")

company.find_employee("Андрей")
company.find_employee("Никита")