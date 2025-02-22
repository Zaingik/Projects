import tkinter as tk
from tkinter import ttk

def button_func():
    text = entry.get() # Only entry has get function

    # label.config(text= "Text Entered")
    label["text"] = text #    Same
    entry["state"] = "disabled" # After entering the text the entry is disabled
    print(label.config()) # Print the options you can work with

# Create a window

window = tk.Tk()

# Widgets

label = ttk.Label(master= window, text="Getting and Setting Widgets")
label.pack()

entry = tk.Entry(master= window)
entry.pack()

button = ttk.Button(master= window, text="Get Text" , command= button_func)
button.pack()

def reset_func():
    label["text"] = "Some text"
    entry["state"] = "normal" # Enable the entry after resetting the text

exercise_button = ttk.Button(master= window, text="Exercise Button", command= reset_func)
exercise_button.pack()

# run 

window.mainloop()











































