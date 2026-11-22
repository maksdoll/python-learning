# Lesson 13.2 task 1

class Car:
    brand = "BMW"

    def __init__(self, model, year,):
        self.model = model
        self.year = year

    def show_info(self):
        print("Модель: ", self.model)
        print("Год выпуска: ", self.year)
        print("Бренд ", self.brand)

Car1 = Car ( "X5", 2020)
Car2 = Car ("X6", 2022)

Car1.show_info()
Car2.show_info()
    