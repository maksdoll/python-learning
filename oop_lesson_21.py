
# Lesson 13.2 task 3

class Employees:
    brand = "Yandex"

    def __init__ (self, name, age, function, salary):
        self.name = name
        self.age = age
        self.function = function
        self.salary = salary

    def change_company(self, new_company):
        Employees.brand = new_company

        Employees1.change_company("VK")


    def show_info(self):
        print("Имя: ", self.name)
        print("Возраст: ", self.age)
        print("Должность: ", self.function)
        print("Зарплата: ", self.salary)
        print("Компания:", self.brand)





Employees1 = Employees ( "Андрей", 27, "Backend Developer", 90000)
Employees2 = Employees ( "Максим", 46, "Frontend Developer", 95000 )
Employees3 = Employees ( "Алексей", 34, "AI - Developer", 105000)
Employees4 = Employees ( "Виктор", 43, "Junior Developer", 110000 )

Employees1.show_info()
Employees2.show_info()
Employees3.show_info()
Employees4.show_info()         
            
            

      
      



