import tkinter as tk
from tkinter import ttk

def exercise_button_func():
    print("Hello")
    
def button_func():
    print("Button clicked")

# window
window = tk.Tk()
window.title("Window and Widgets")
window.geometry("800x500")

# ttk label
label = ttk.Label(master = window , text = "This is a test")
label.pack() # TODO: Place label in middle of bottom below first one ,
# when placed below the first one it will be placed in the middle of the bottom 

# tk Text Box
Text_box = tk.Text(master = window)
Text_box.pack() # Place text box in middle of top

# ttk entry

entry = ttk.Entry(master = window)
entry.pack()

# exercise label

exercise_label = ttk.Label(master = window , text = "my label")
exercise_label.pack()

# ttk button
button = ttk.Button(master = window , text = "Click me" , 
                    command= button_func)
button.pack()

# exercise button
# FIXME: exercise_button = ttk.Button(master = window , 
#                              text = "Exercise Button" ,
#                              command= exercise_button_func)
exercise_button = ttk.Button(master = window , 
                             text = "Exercise Button" , 
                             command= lambda: print("Hello"))
exercise_button.pack()


# run

window.mainloop() # Update the GUI and check for events
print("Hello") # Display the hello message when the window closes