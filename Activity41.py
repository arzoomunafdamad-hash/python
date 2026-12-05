from tkinter import *
from tkinter import messagebox
root = Tk()
root.title("~~DENOMINATION COUNTER~~")
root.configure(bg="pink")
root.geometry("650x400")

label1 = Label(root,
    text="Hello! Welcome to the Denomination Counter App.",
    font=("Bradly Hand", 12), bg="lightblue")

label1.place(relx=0.5, y=340, anchor=CENTER)

def msg():
    MsgBox = messagebox.askyesno(
        "Thank you!", "Would you like to continue?")
    if MsgBox:
        topwin()

button1 = Button(root, 
                 text="Click here to continue", 
                 command=msg, 
                 font=("Bradly Hand", 12), 
                 bg="grey",
                 fg="pink",)

button1.place(x=260, y=360)

def topwin():
    top = Toplevel()
    top.title("Denomination Counter")
    top.configure(bg="lightblue")
    top.geometry("600x350+50+50")

    label = Label(top, text="Enter the number of notes for each denomination:", font=("Bradly Hand", 12), bg="pink", anchor=CENTER)
    entry = Entry(top)
    lb1 = Label(top, text="Here are the numbers of notes for each denomination you entered:", font=("Bradly Hand", 12), bg="grey", anchor=CENTER)


    l1 = Label(top, text="2000", font=("Bradly Hand", 12), bg="pink")
    l2 = Label(top, text="500", font=("Bradly Hand", 12), bg="pink")
    l3 = Label(top, text="200", font=("Bradly Hand", 12), bg="pink")

    t1 = Entry(top)
    t2 = Entry(top) 
    t3 = Entry(top)

    def calculator():
        try:
            global amount
            amount = int(entry.get())
            note2000 = amount // 2000
            amount %= 2000
            note500 = amount // 500
            amount %= 500
            note100 = amount // 100

            t1.delete(0, END)
            t2.delete(0, END)
            t3.delete(0, END)

            t1.insert(END, str(note2000))
            t2.insert(END, str(note500))
            t3.insert(END, str(note100))
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid integer amount.")

    btn = Button(top, text="Calculate", command=calculator, font=("Bradly Hand", 12), bg="grey", fg="black")

    label.place(x=100, y=50)
    entry.place(x=200, y=80)
    btn.place(x=240, y=120)
    lb1.place(x=100, y=170)

    l1.place(x=180, y=200)
    l2.place(x=180, y=230)  
    l3.place(x=180, y=260)

    t1.place(x=270, y=200)
    t2.place(x=270, y=230)
    t3.place(x=270, y=260)

    top.mainloop()

root.mainloop()
