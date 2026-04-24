import tkinter as tk

root = tk.Tk()
root.title("Calculator")
root.geometry("320x450")
root.configure(bg="#1e1e1e")


entry = tk.Entry(
    root,
    font=("Arial", 24),
    bd=0,
    bg="#2d2d2d",
    fg="white",
    justify="right"
)
entry.grid(row=0, column=0, columnspan=4, sticky="nsew", ipadx=8, ipady=20)


for i in range(6):
    root.rowconfigure(i, weight=1)
for j in range(4):
    root.columnconfigure(j, weight=1)


def click(value):
    entry.insert(tk.END, value)

def clear():
    entry.delete(0, tk.END)

def calculate():
    try:
        result = eval(entry.get(), {"__builtins__": None}, {})
        entry.delete(0, tk.END)
        entry.insert(tk.END, result)
    except:
        entry.delete(0, tk.END)
        entry.insert(tk.END, "Error")


btn_style = {
    "font": ("Arial", 14),
    "bd": 0,
    "fg": "white",
    "activebackground": "#5C3972"
}


num_bg = "#3c3f41"
op_bg = "#007acc"
clear_bg = "#2c5b60"

buttons = [
    ('7',1,0), ('8',1,1), ('9',1,2), ('/',1,3),
    ('4',2,0), ('5',2,1), ('6',2,2), ('*',2,3),
    ('1',3,0), ('2',3,1), ('3',3,2), ('-',3,3),
    ('0',4,0), ('.',4,1), ('=',4,2), ('+',4,3),
]


for (text, row, col) in buttons:
    if text == "=":
        tk.Button(
            root,
            text=text,
            **btn_style,
            bg=op_bg,
            command=calculate
        ).grid(row=row, column=col, sticky="nsew", padx=2, pady=2)
    else:
        tk.Button(
            root,
            text=text,
            **btn_style,
            bg=num_bg,
            command=lambda t=text: click(t)
        ).grid(row=row, column=col, sticky="nsew", padx=2, pady=2)


tk.Button(
    root,
    text="C",
    font=("Arial", 14),
    bd=0,
    fg="white",
    bg=clear_bg,
    activebackground="#c9302c",
    command=clear
).grid(row=5, column=0, columnspan=4, sticky="nsew", padx=2, pady=2)


root.mainloop()