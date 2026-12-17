import math

def perform_calculation(a, b=None, operator=None):
    if operator == '+':
        return a + b
    elif operator == '-':
        return a - b
    elif operator == '*':
        return a * b
    elif operator == '/':
        if b == 0:
            return "Делить на 0 нельзя"
        else:
            return a / b
    elif operator == "**":
        return a ** b
    elif operator == "sqrt" or operator == "корень":
        if a < 0:
            return "Квадратного корня из отрицательного числа не существует"
        elif a == 0:
            return 0
        else:
            return math.sqrt(a)
    elif operator == "!" or operator == "factorial":
        if a < 0:
            return "Факториала из отрицательного числа не существует"
        elif a == 0:
            return 1
        else:
            return math.factorial(int(a))
    else:
        return "Такой функции нет в калькуляторе"

def format_result(result):
    if isinstance(result, float) and result.is_integer():
        return int(result)
    else:
        return result

def calculator():
    a = float(input())
    operator = input()

    if operator == "sqrt" or operator == "корень":
        result = perform_calculation(a, operator=operator)
        if result == "Квадратного корня из отрицательного числа не существует":
            print(result)
            return
    elif operator == "!" or operator == "factorial":
        result = perform_calculation(a, operator=operator)
        if result == "Факториала из отрицательного числа не существует":
            print(result)
            return
    else:
        b = float(input())
        result = perform_calculation(a, b, operator)
        if result == "Делить на 0 нельзя":
            print(result)
            return
    print(f"Результат: {format_result(result)}")

    while True:
        operator = input()
        if operator in ["+", "-", "*", "/", "**"]:
            c = float(input())
            result = perform_calculation(result, c, operator)
            if result == "Делить на 0 нельзя":
                print(result)
                return
            print(f"Результат: {format_result(result)}")
        elif operator == "sqrt" or operator == "корень":
            result = perform_calculation(result, operator=operator)
            if result == "Квадратного корня из отрицательного числа не существует":
                print(result)
                return
            print(f"Результат: {format_result(result)}")
        elif operator == "!" or operator == "factorial":
            result = perform_calculation(result, operator=operator)
            if result == "Факториала из отрицательного числа не существует":
                print(result)
                return
            print(f"Результат: {format_result(result)}")
        else:
            print("")
            break

calculator()