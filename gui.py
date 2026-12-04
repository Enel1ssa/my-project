import tkinter as tk

def on_button_click(value):
    current = entry.get()
    if value == 'C':
        entry.delete(0, tk.END)
    elif value == '=':
        try:
            result = eval(current)
            entry.delete(0, tk.END)
            entry.insert(0, str(result))
        except ZeroDivisionError:
            entry.delete(0, tk.END)
            entry.insert(0, "Деление на 0")
        except Exception:
            entry.delete(0, tk.END)
            entry.insert(0, "Ошибка")
    else:
        entry.insert(tk.END, value)

# Настройка главного окна
root = tk.Tk()
root.title("Калькулятор")
root.resizable(False, False)

# Поле ввода
entry = tk.Entry(root, width=16, font=('Arial', 24), borderwidth=2, relief="solid", justify='right')
entry.grid(row=0, column=0, columnspan=4, padx=10, pady=10)

# Кнопки
buttons = [
    '7', '8', '9', '/',
    '4', '5', '6', '*',
    '1', '2', '3', '-',
    'C', '0', '=', '+'
]

row_val = 1
col_val = 0

for button in buttons:
    action = lambda x=button: on_button_click(x)
    tk.Button(root, text=button, width=5, height=2, font=('Arial', 18), command=action).grid(row=row_val, column=col_val, padx=5, pady=5)
    col_val += 1
    if col_val > 3:
        col_val = 0
        row_val += 1

root.mainloop()