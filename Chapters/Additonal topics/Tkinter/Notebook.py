import tkinter as tk
from tkinter import ttk

# Create a window
window = tk.Tk()
window.title("Tab Widget")
window.geometry("600x400")

# Notebook Widgets
notebook = ttk.Notebook(window)

# TODO: Create tabs 1 
tab_1=ttk.Frame(notebook, width= 100 ,
                height= 100)
tab_1.pack_propagate(False)

# Add widgets to tab 1 
label_1 = ttk.Label(tab_1 , text= "Label 1")
label_1.pack()
button_1 = ttk.Button(tab_1 , text = "Button 1")
button_1.pack()

# FIXME: Create tabs 2     
tab_2=ttk.Frame(notebook)

# Add widgets to tab 2

label_2 = ttk.Label(tab_2 , text= "Label 2")
label_2.pack()
entry_2 = ttk.Entry(tab_2 , text = "Button 2")
entry_2.pack()


# Add tabs
notebook.add(tab_1, text="Tab 1")
notebook.add(tab_2, text="Tab 2")

notebook.pack()

# Exercise
tab_3 = ttk.Frame(notebook) # TODO: Frame always in the one you want

label_3 = ttk.Label(tab_3, text="Exercise Label")
label_3.pack()
button_3 = ttk.Button(tab_3, text="Exercise Button 3")
button_3.pack()
button_4 = ttk.Button(tab_3, text="Exercise Button 4")
button_4.pack()


notebook.add(tab_3, text="Exercise")
notebook.pack()
# Run

window.mainloop()


































