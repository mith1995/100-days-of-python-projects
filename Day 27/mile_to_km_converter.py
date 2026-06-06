from tkinter import *

window = Tk()
window.title("Mile to Km Converter")
window.minsize(300, 200)

#Label
label = Label(text="Is equal to", font=("Arial", 12, "bold"))
label.grid(column=0, row=1)

#Input mile value
input_mile = Entry(width=10)
input_mile.focus()
input_mile.grid(column=1, row=0)

#mile label
mile_label = Label(text="Mile")
mile_label.grid(column=2, row=0)

#km value
km_text_label = Label()
km_text_label.grid(column=1, row=1)

#mile label
km_label = Label(text="Km")
km_label.grid(column=2, row=1)

def convert_mile_to_km():
    km_value = float(input_mile.get()) * 1.609344
    print(km_value)
    km_text_label["text"] = km_value

#Button calculate
btn_calc = Button(text="Calculate", command=convert_mile_to_km)
btn_calc.grid(column=1, row=2)

window.mainloop()