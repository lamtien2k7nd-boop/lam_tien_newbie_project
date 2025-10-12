import tkinter as tk
from math import *

root = tk.Tk()
root.title("Cang cu lây tỏ =)))")
root.geometry("500x500")

canvas = tk.Canvas(root, width=300, height=80, bg='light blue')
canvas.grid(row=0, column=0, columnspan=4, padx=10, pady=10)

current_input = ""
last_ans = ""

def update_canvas(text):
    canvas.delete("all")
    canvas.create_text(150, 40, text=text, font=("Arial", 20))

def button_click(value):
    global current_input
    current_input += str(value)
    update_canvas(current_input)

def clear():
    global current_input
    current_input = ""
    update_canvas("")

def delete():
    global current_input
    current_input = current_input[:-1]
    update_canvas(current_input)

def calculate():
    global current_input, last_ans
    try:
        result = str(eval(current_input.replace("^", "**")))
        last_ans = current_input
        current_input = result
        update_canvas(result)
    except:
        current_input = ""
        update_canvas("Lỗi")

def recall_ans():
    global current_input
    current_input = last_ans
    update_canvas(current_input)

buttons = [
    ("7", 1, 0), ("8", 1, 1), ("9", 1, 2), ("+", 1, 3),
    ("4", 2, 0), ("5", 2, 1), ("6", 2, 2), ("-", 2, 3),
    ("1", 3, 0), ("2", 3, 1), ("3", 3, 2), ("x", 3, 3),
    ("0", 4, 0), ("AC", 4, 1), ("=", 4, 2), ("/", 4, 3),
    ("DEL", 5, 0, 4), ("xª", 6, 0), ("Ans", 6, 1), ("π", 6, 2),
    ("(", 1, 5), (")", 1, 6),(".", 2, 5)
]

for btn in buttons:
    text, row, col = btn[:3]
    colspan = btn[3] if len(btn) == 4 else 1
    cmd = {
        "=": calculate,
        "AC": clear,
        "DEL": delete,
        "+": lambda t=text: button_click(t),
        "-": lambda t=text: button_click(t),
        "x": lambda: button_click("*"),
        "/": lambda: button_click("/"),
        "xª": lambda: button_click("^"),
        "Ans": recall_ans,
        "π": lambda: button_click("pi"),
        "(": lambda: button_click("("),
        ")": lambda: button_click(")"),
        ".": lambda: button_click(".")
    }.get(text, lambda t=text: button_click(t))
    tk.Button(root, text=text, padx=40, pady=20, command=cmd).grid(row=row, column=col, columnspan=colspan, sticky="we")

root.mainloop()