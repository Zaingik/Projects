import tkinter as tk
from tkinter import ttk

# Create a window
window = tk.Tk()
window.title("Grid")
window.geometry("600x400")

# Widgets
label_1 = ttk.Label(window , text= "Label 1" , background= "red")
label_2 = ttk.Label(window , text= "Label 2" , background= "yellow")
label_3 = ttk.Label(window , text= "Label 3" , background= "blue")
label_4 = ttk.Label(window , text= "Label 4" , background= "green")
button_1 = ttk.Button(window , text = "Button 1")
button_2 = ttk.Button(window , text = "Button 2")
entry_1 = ttk.Entry(window , text="Entry 1")

# Define a grid
# TODO: window.columnconfigure(0 , weight= 1)
# window.columnconfigure(1 , weight= 1)
# window.columnconfigure(2 , weight= 1)
# window.columnconfigure(3 , weight= 10)

# Tuple used for multiple columns of same weight
# FIXME: Without the use of uniform weight the column that have widget will not be equal
window.columnconfigure((0 , 1 , 2) , weight= 1 , uniform = "a")
window.columnconfigure(3 , weight= 2 , uniform= "a")
window.rowconfigure(0 , weight= 1 , uniform= "a")
window.rowconfigure(1 , weight= 1 , uniform= "a")
window.rowconfigure(2 , weight= 1 , uniform= "a")
window.rowconfigure(3 , weight= 3 , uniform= "a")

# place the widgets
label_1.grid(row= 0 , column= 0 , sticky= "nsew")
# label_2.grid(row= 0 , column= 2 , sticky= "nsew")


label_2.grid(row= 1 , column= 1 , rowspan= 3 , sticky= "nsew")
# TODO: ipady will cause label_1 to shrink
label_3.grid(row= 1 , column= 0 , columnspan= 3,  sticky= "nsew" , 
             padx= 20 , pady= 10)
label_4.grid(row= 3 , column= 3 , sticky= "se")

# Exercise
button_1.grid(row= 0 , column= 3 , sticky= "nsew")
button_2.grid(row= 2 , column= 2 , sticky= "nsew")
entry_1.grid(row= 3 , column= 3 , sticky= "we")



# Run
window.mainloop()














































