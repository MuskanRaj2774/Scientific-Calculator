import tkinter as tk
from math import *

root = tk.Tk()
root.title("Scientific Calculator")
root.geometry("420x600")
root.configure(bg="black")

entry = tk.Entry(root, width=25, font=("Arial", 24), justify="right")
entry.grid(row=0, column=0, columnspan=4, pady=20)

def click(value):
    current = entry.get()
    entry.delete(0, tk.END)
    entry.insert(0, current + str(value))

def clear():
    entry.delete(0, tk.END)

def calculate():
    try:
        result = eval(entry.get())
or        entry.delete(0, tk.END)
        entry.insert(0, result)
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

buttons = [
    ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
    ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
    ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
    ('0', 4, 0), ('.', 4, 1), ('+', 4, 2), ('=', 4, 3),
]

for (text, row, col) in buttons:
    if text == '=':
        button = tk.Button(root, text=text, width=8, height=3, command=calculate, bg="orange")
    else:
        button = tk.Button(root, text=text, width=8, height=3,
                           command=lambda t=text: click(t))
    button.grid(row=row, column=col)

clear_button = tk.Button(root, text="C", width=34, height=3, command=clear, bg="red")
clear_button.grid(row=5, column=0, columnspan=4)

root.mainloop()