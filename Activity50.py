from tkinter import *
window = Tk()
window.title("Event Handler")
window.geometry("400x300")

def handle_click(event):
    print("\nthe button was clicked!")
    print("Hello and Welcome to the event handler demo.")
button = Button(text="Click Me!")
button.pack()
button.bind("<Button-1>", handle_click)
window.mainloop()