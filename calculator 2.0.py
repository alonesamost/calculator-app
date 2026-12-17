import tkinter as tk
import math

def perform_calculation(a, b=None, operator=None):
    try:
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
        elif operator == "sqrt" or operator == "√":
            if a < 0:
                return "Отрицательное число под корнем!"
            elif a == 0:
                return 0
            else:
                return math.sqrt(a)
        elif operator == "!" or operator == "factorial":
            if a < 0:
                return "Отрицательное число в факториале!"
            elif a == 0:
                return 1
            else:
                return math.factorial(int(a))
        else:
            return "Такой функции нет в калькуляторе!"
    except Exception as e:
        return f"Ошибка: {e}"

def format_result(result):
    if isinstance(result, float) and result.is_integer():
        return int(result)
    else:
        return result

def on_click(btn_value, entry=None):
    current_text = entry.get()
    if btn_value == "=":
        try:
            if "!" in current_text:
                number = int(current_text.replace("!", ""))
                if number < 0:
                    result = "Отрицательное число в факториале!"
                elif number == 0:
                    result = 1
                else:
                    result = math.factorial(number)
            elif "√" in current_text:
                number = float(current_text.replace("√", ""))
                if number < 0:
                    result = "Отрицательное число под корнем!"
                elif number == 0:
                    result = 0
                else:
                    result = math.sqrt(number)
            else:
                result = eval(current_text)

            entry.delete(0, tk.END)
            entry.insert(tk.END, format_result(result))
        except Exception as e:
            entry.delete(0, tk.END)
            entry.insert(tk.END, "Ошибка")
    elif btn_value == "C":
        entry.delete(0, tk.END)
    elif btn_value == "backspace":
        entry.delete(len(current_text) - 1, tk.END)
    else:
        entry.insert(tk.END, btn_value)

root = tk.Tk()
root.title("калькулятор")

entry = tk.Entry(root, width = 34, font=("Times New Roman", 18), borderwidth=2)
entry.grid(row=0, column=0, columnspan=4, padx=1, pady=1)

delete_button = tk.Button(root, text="del", width=7, height=1, borderwidth=2, font=("Times New Roman", 16), command=lambda: on_click("backspace", entry))
delete_button.grid(row=0, column=4, padx=1, pady=1)

buttons = ["7", "8", "9", "/", "√",
           "6", "5", "4", "*", "^",
           "1", "2", "3", "-", "!",
           "0", ".", "=", "+", "C"]

row = 1
col = 0

for button in buttons:
    action = lambda x = button: on_click(x, entry)
    tk.Button(root, text=button, width=7, height=3, font=("Times New Roman", 20), command=action, borderwidth=2).grid(row=row, column=col, padx=1, pady=1)
    col += 1
    if col > 4:
        col = 0
        row += 1

root.mainloop()