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


