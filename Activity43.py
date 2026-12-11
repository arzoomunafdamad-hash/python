from tkinter import *
from datetime import date

root = Tk()
root.title("Getting Started with Widgets")
root.geometry("400x300")

lbl = Label(root, text="Hello, There!", fg="black", bg="#fdb6c8",height=5, width=200)
lbl.pack(pady=10)

name_lbl = Label(root, text="Enter your name:", bg="#b8ec94", fg="black", width=400)
name_lbl.pack()

name_entry = Entry(root, width=30)
name_entry.pack(pady=10)

text_box = Text(root, height=5, width=45)
text_box.pack(pady=10)

def display():
    name = name_entry.get()
    if name.strip():
        text_box.delete("1.0", END)
        greet = f"Hello,{name}\n"
        message = f"Welcome to the application!\n Today's date is {date.today()}."
        text_box.insert(END, greet + message)
    else:
        text_box.delete("1.0", END)
        text_box.insert(END, "Please enter your name.")

btn = Button(root, text="Enter", command=display, bg="#b6dbfd", fg="black")
btn.pack()

root.mainloop()