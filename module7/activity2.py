from tkinter import *
from datetime import date

window = Tk()
window.title("getting started with widgets")
window.geometry("400x300")

lbl = Label(window, text="hi!",bg="blue",fg="white",height=1,width=300)
lbl.pack()

name_lbl = Label(window,text="your name please",bg="blue",fg="white")
name_lbl.pack()

name_entry = Entry()
name_entry.pack()

def display():
    name = name_entry.get()
    global message
    message = f"hi there,{name}.\nWelcome to the tkinter module.\nToday is {date.today()}"
    text_box.insert(END,message)

text_box = Text(height=3)

btn = Button(window, text="begin", bg="white", fg="blue", command=display)
btn.pack()

text_box.pack()

window.mainloop()