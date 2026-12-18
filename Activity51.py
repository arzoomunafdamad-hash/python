from tkinter import *
from tkinter import messagebox     
root = Tk()
root.title("Message Box")
root.geometry("400x300")
root.configure(bg="#ffbceb")
def msg():

    messagebox.showwarning("alert!", "Stop! Virus detected!")

def msg1():

    messagebox.showerror("Error", "An error has occurred, please check the code!")

def msg2():

    messagebox.showinfo("Information", "Display information!")

def msg3():

    messagebox.askquestion("Question", "Are you ready for dare?")

def msg4():

    messagebox.askokcancel("Ask", "Select your option?")

button = Button(root, text="Scan for Viruses", command=msg, bg="#f5ffbc", fg="black")
button.place(x=40, y=50)
button = Button(root, text="Error Message", command=msg1, bg="#f5ffbc", fg="black")
button.place(x=40, y=100)
button = Button(root, text="Show Information", command=msg2, bg="#f5ffbc", fg="black")
button.place(x=40, y=150)
button = Button(root, text="Ask Question", command=msg3, bg="#f5ffbc", fg="black")
button.place(x=40, y=200)
button = Button(root, text="Ask Ok Cancel", command=msg4, bg="#f5ffbc", fg="black")
button.place(x=40, y=250)
root.mainloop()
