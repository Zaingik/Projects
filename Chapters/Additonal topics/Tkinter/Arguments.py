import tkinter as tk
from tkinter import ttk

# Window creation
window = tk.Tk()
window.title("Buttons , Functions and Arguments")

def button_func():
    print("Button clicked")
    print(entry_string.get())

def outer_func(parameter):
    def inner_func():
        print("Button clicked")
        print(parameter.get())
    return inner_func

# Widgets
entry_string = tk.StringVar(value= "test")
entry = ttk.Entry(window , textvariable= entry_string)
entry.pack()

# Button

button = ttk.Button(window , text= "button" , command= outer_func(entry_string))
# button = ttk.Button(window , text= "button" , command = lambda : button_func())
# Returns the function button_func() to command 
# TODO: Command returns the value as None as not defined in the function but
# when we use lambda function it returns the value of the function
button.pack()


# run
window.mainloop()






































