import tkinter as tk
from tkinter import ttk

# Window 
window = tk.Tk()

# Widgets

string_var = tk.StringVar(value= "ABCD")

label = ttk.Label(master= window, text="Hello World" , textvariable= string_var)
label.pack()
# Both change simultaneously
entry = ttk.Entry(master= window , textvariable= string_var)
entry.pack()

def button_func():
    text = string_var.get()
    print(text)
    string_var.set("Button Clicked")

button = ttk.Button(master= window , text= "button" , command= button_func)
button.pack()

exercise_string = tk.StringVar(value= "Exercise")
# exercise_string.set("Exercise") # Same

entry_1 = ttk.Entry(master= window , textvariable= exercise_string)
entry_1.pack()

entry_2 = ttk.Entry(master= window , textvariable= exercise_string)
entry_2.pack()

label = ttk.Label(master= window , textvariable = exercise_string)
label.pack()


# run

window.mainloop()



























