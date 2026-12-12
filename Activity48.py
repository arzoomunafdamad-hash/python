import tkinter as tk
root = tk.Tk()
root.title("Simple Calculator")
root.geometry("400x400")


def add():
    try:
        result = float(entry1.get()) + float(entry2.get())
        result_label.config(text=f"Result: {result}")
    except ValueError:
        result_label.config(text="Error: Enter valid numbers")


def subtract():
    try:
        result = float(entry1.get()) - float(entry2.get())
        result_label.config(text=f"Result: {result}")
    except ValueError:
        result_label.config(text="Error: Enter valid numbers")


def multiply():
    try:
        result = float(entry1.get()) * float(entry2.get())
        result_label.config(text=f"Result: {result}")
    except ValueError:
        result_label.config(text="Error: Enter valid numbers")


def divide():
    try:
        result = float(entry1.get()) / float(entry2.get())
        result_label.config(text=f"Result: {result}")
    except ZeroDivisionError:
        result_label.config(text="Error: Cannot divide by zero")
    except ValueError:
        result_label.config(text="Error: Enter valid numbers")


entry1 = tk.Entry(root)
entry1.pack(pady=9)

entry2 = tk.Entry(root)
entry2.pack(pady=9)


tk.Button(root, text="+", height=2, width=7, command=add, bg="#66e9cd",fg="black").pack()
tk.Button(root, text="-", height=2, width=7, command=subtract, bg="#66e9cd",fg="black").pack()
tk.Button(root, text="*", height=2, width=7, command=multiply, bg="#66e9cd",fg="black").pack()
tk.Button(root, text="/", height=2, width=7, command=divide, bg="#66e9cd",fg="black").pack()


result_label = tk.Label(root, text="Result:", bg='#f0829e', fg='black')
result_label.pack(pady=10)

root.mainloop()
