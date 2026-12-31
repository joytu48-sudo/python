from tkinter import *
window = Tk()
window.title("login app")
window.geometry("400x400")

frame = Frame(master=window, height=200, width=360, bg="blue")
frame.place(x=20,y=0)

name_lbl = Label(frame, text="full name", bg ="beige", fg="black", width=12)
name_lbl.place(x=20,y=20)
name_entry = Entry(frame)
name_entry.place(x=150,y=20)

email_lbl = Label(frame, text="email address", bg ="beige", fg="black", width=12)
email_lbl.place(x=20,y=80)
email_entry = Entry(frame)
email_entry.place(x=150,y=80)

password_lbl = Label(frame, text="password", bg ="beige", fg="black", width=12)
password_lbl.place(x=20,y=140)
password_entry = Entry(frame, show="*")
password_entry.place(x=150,y=140)

def display():
    name = name_entry.get()
    msg = f"hi there {name}.\nGood job on creating a new account."
    textbox.insert(END, msg)

textbox = Text(window, bg="white", fg="blue")
textbox.place(y=250)

btn = Button(window, text="create account", command=display, bg="red")
btn.place(x=130, y=210)

window.mainloop()
