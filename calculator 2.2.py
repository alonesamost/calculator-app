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
            current_text = current_text.replace("^", "**")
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
            entry.insert(tk.END, "")
    elif btn_value == "C":
        entry.delete(0, tk.END)
    elif btn_value == "backspace":
        entry.delete(len(current_text) - 1, tk.END)
    else:
        entry.insert(tk.END, btn_value)

root = tk.Tk()
root.title("калькулятор")
root.configure(bg="black")

root.resizable(False, False)
root.minsize(600, 530)
root.maxsize(600, 530)

entry = tk.Entry(root, width=34, bg="black", fg="white", font=("Times New Roman", 20), borderwidth=2)
entry.grid(row=0, column=0, columnspan=4, padx=1, pady=1)

delete_button = tk.Button(root, text="del", width=7, height=1, bg="black", fg="orange", font=("Times New Roman", 20),
                          command=lambda: on_click("backspace", entry))
delete_button.grid(row=0, column=4, padx=1, pady=1)

button_7 = tk.Button(root, text="7", width=7, height=3, bg="black", fg="white", font=("Times New Roman", 20),
                     command=lambda: on_click("7", entry))
button_7.grid(row=1, column=0, padx=1, pady=1)

button_8 = tk.Button(root, text="8", width=7, height=3, bg="black", fg="white", font=("Times New Roman", 20),
                     command=lambda: on_click("8", entry))
button_8.grid(row=1, column=1, padx=1, pady=1)

button_9 = tk.Button(root, text="9", width=7, height=3, bg="black", fg="white", font=("Times New Roman", 20),
                     command=lambda: on_click("9", entry))
button_9.grid(row=1, column=2, padx=1, pady=1)

button_divide = tk.Button(root, text="/", width=7, height=3, bg="black", fg="orange", font=("Times New Roman", 20),
                          command=lambda: on_click("/", entry))
button_divide.grid(row=1, column=3, padx=1, pady=1)

button_sqrt = tk.Button(root, text="√", width=7, height=3, bg="black", fg="orange", font=("Times New Roman", 20),
                        command=lambda: on_click("√", entry))
button_sqrt.grid(row=1, column=4, padx=1, pady=1)

button_6 = tk.Button(root, text="6", width=7, height=3, bg="black", fg="white", font=("Times New Roman", 20),
                     command=lambda: on_click("6", entry))
button_6.grid(row=2, column=0, padx=1, pady=1)

button_5 = tk.Button(root, text="5", width=7, height=3, bg="black", fg="white", font=("Times New Roman", 20),
                     command=lambda: on_click("5", entry))
button_5.grid(row=2, column=1, padx=1, pady=1)

button_4 = tk.Button(root, text="4", width=7, height=3, bg="black", fg="white", font=("Times New Roman", 20),
                     command=lambda: on_click("4", entry))
button_4.grid(row=2, column=2, padx=1, pady=1)

button_multiply = tk.Button(root, text="*", width=7, height=3, bg="black", fg="orange", font=("Times New Roman", 20),
                            command=lambda: on_click("*", entry))
button_multiply.grid(row=2, column=3, padx=1, pady=1)

button_power = tk.Button(root, text="^", width=7, height=3, bg="black", fg="orange", font=("Times New Roman", 20),
                         command=lambda: on_click("^", entry))
button_power.grid(row=2, column=4, padx=1, pady=1)

button_1 = tk.Button(root, text="1", width=7, height=3, bg="black", fg="white", font=("Times New Roman", 20),
                     command=lambda: on_click("1", entry))
button_1.grid(row=3, column=0, padx=1, pady=1)

button_2 = tk.Button(root, text="2", width=7, height=3, bg="black", fg="white", font=("Times New Roman", 20),
                     command=lambda: on_click("2", entry))
button_2.grid(row=3, column=1, padx=1, pady=1)

button_3 = tk.Button(root, text="3", width=7, height=3, bg="black", fg="white", font=("Times New Roman", 20),
                     command=lambda: on_click("3", entry))
button_3.grid(row=3, column=2, padx=1, pady=1)

button_minus = tk.Button(root, text="-", width=7, height=3, bg="black", fg="orange", font=("Times New Roman", 20),
                         command=lambda: on_click("-", entry))
button_minus.grid(row=3, column=3, padx=1, pady=1)

button_factorial = tk.Button(root, text="!", width=7, height=3, bg="black", fg="orange", font=("Times New Roman", 20),
                             command=lambda: on_click("!", entry))
button_factorial.grid(row=3, column=4, padx=1, pady=1)

button_0 = tk.Button(root, text="0", width=7, height=3, bg="black", fg="white", font=("Times New Roman", 20),
                     command=lambda: on_click("0", entry))
button_0.grid(row=4, column=0, padx=1, pady=1)

button_dot = tk.Button(root, text=".", width=7, height=3, bg="black", fg="white", font=("Times New Roman", 20),
                       command=lambda: on_click(".", entry))
button_dot.grid(row=4, column=1, padx=1, pady=1)

button_equals = tk.Button(root, text="=", width=7, height=3, bg="orange", fg="white", font=("Times New Roman", 20),
                          command=lambda: on_click("=", entry))
button_equals.grid(row=4, column=2, padx=1, pady=1)

button_plus = tk.Button(root, text="+", width=7, height=3, bg="black", fg="orange", font=("Times New Roman", 20),
                        command=lambda: on_click("+", entry))
button_plus.grid(row=4, column=3, padx=1, pady=1)

button_clear = tk.Button(root, text="C", width=7, height=3, bg="black", fg="orange", font=("Times New Roman", 20),
                         command=lambda: on_click("C", entry))
button_clear.grid(row=4, column=4, padx=1, pady=1)

root.mainloop()