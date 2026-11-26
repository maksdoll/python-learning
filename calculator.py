from unittest import result


def add (a,b):
    try:  
        a = float(input("Введите первое число: "))
        b = float(input("Введите второе число: "))

        result = add(a, b)
        result = a+b
        print("Сложение: ", result)

    except ValueError:
        print("Ошибка! Нужно ввести число.")
        return

def subtract(a,b):
    try:
        a = float(input("Введите первое число: "))
        b = float(input("Введите второе число: "))

        result = subtract(a, b)
        result = a-b
        print("Вычитание: ", result)
        
    except ValueError:
        print("Ошибка! Нужно ввести число.")
        return result

def multiply(a,b):
    try:
        a = float(input("Введите первое число: "))
        b = float(input("Введите второе число: "))

        result = multiply(a, b)
        result = a*b
        print("Умножение: ", result)
    except ValueError:
        print("Ошибка! Нужно ввести число.")
        return result


def divide(a,b):
    try:
        a = float(input("Введите первое число: "))
        b = float(input("Введите второе число: "))
        if b == 0:
            return("Ошибка: деление на ноль!")
        result = divide(a, b)
        result = a/b
        print("Деление: ", result) 
        
    
    except ValueError:
        print("Ошибка! Нужно ввести число.")
        return result


def add(a, b):
    result = a+b
    return result

def subtract(a, b):
    result = a-b
    return result

def multiply(a, b):
    result = a*b
    return result

def divide(a, b):
    if b == 0:
         return "Ошибка: деление на ноль!"
    result = a/b
    
    return result
try:
    a = float(input("Введите первое число: "))
    b = float(input("Введите второе число: "))

    result_add = add (a,b)
    result_subtract = subtract (a,b)
    result_multiply = multiply (a,b)
    result_divide = divide(a, b)
    print("Деление: ", result_divide)
    print("Сложение: ", result_add)
    print("Вычитание: ", result_subtract)
    print("Умножение: ", result_multiply)


except ValueError:
    print("Ошибка! Нужно ввести число.")





