from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk
window = Tk()
window.title("MY POLOROID ALBUM")
window.geometry("600x600")

title = Label(window, text="MY POLAROID ALBUM",fg="black", bg="pink", width =40)
title.pack(pady=10)
img = Image.open('paris.jpg')
img = img.resize((300, 180))
photo= ImageTk.PhotoImage(img)
pic= Label(window, image=photo)
pic.pack(pady=5)

def show_messasge():
    messagebox.showinfo("Great!", "You clicked the photo!")
msg_btn = Button(window, text ='Click to React',bg ="pink", fg="black", command=show_messasge)
msg_btn.pack(pady=5)


def show_details():
    top = Toplevel()
    top.title("Details")
    top.geometry("200x120")
    info = Label(top, text= 'Taken on: 31st October 2026')
    info.pack(pady=10)
    place = Label(top, text= 'Place: Paris, France')
    place.pack()
    top.mainloop()
details_btn = Button(window, text ='Show Details',bg ="lightblue", fg="black", command=show_details)
details_btn.pack(pady=5)

window.mainloop()