from tkinter import *
window = Tk()
window.title("Calculator")
window.geometry("400x400")

def calculate():
    print(int(numBer.get()) * int(numBer2.get()))

number = Label(window, text="Number 1")
number.grid(row=1, column=1)
numBer = Entry(window)
numBer.grid(row=1, column=2)

number2 = Label(window, text="Number 2")
number2.grid(row=2, column=1)
numBer2 = Entry(window)
numBer2.grid(row=2, column=2)

calculate_button = Button(window, text="Calculate", command=calculate)
calculate_button.grid(row=3, column=2)

window.mainloop()