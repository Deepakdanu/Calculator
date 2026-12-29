import tkinter as tk

def calculate(op):
    try:
        a = float(first.get())
        b = float(second.get())
        if op == "+":
            answer = a + b
        elif op == "-":
            answer = a - b
        elif op == "*":
            answer = a * b
        else:
            answer = a / b
        result.config(text=f"Result: {answer}")
    except ValueError:
        result.config(text="Enter valid numbers")
    except ZeroDivisionError:
        result.config(text="Cannot divide by zero")

window = tk.Tk()
window.title("Calculator")

first = tk.Entry(window)
first.pack(padx=20, pady=5)
second = tk.Entry(window)
second.pack(padx=20, pady=5)

for op in ["+", "-", "*", "/"]:
    tk.Button(window, text=op, width=10,
              command=lambda o=op: calculate(o)).pack(pady=2)

result = tk.Label(window, text="Result:")
result.pack(pady=10)

window.mainloop()
"""made by dd"""