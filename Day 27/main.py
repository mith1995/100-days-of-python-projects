from tkinter import *

window = Tk()
window.title("My first GUI Program")
window.minsize(500, 300)
window.config(padx=100, pady=200)

label = Label(text="I Am a Label", font=("Arial", 24, "bold"))
label.grid(column=0, row=0)

def change_label():
    # label["text"] = "New Label, change while clicking on button"
    label.config(text=input.get())

button = Button(text="Click Me", command=change_label)
button.grid(column=1, row=1)

new_button = Button(text="New Button")
new_button.grid(column=2, row=0)

# Input Entry
input = Entry(width=10)
input.grid(column=3, row=2)

window.mainloop()