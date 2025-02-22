import tkinter as tk
from tkinter import ttk

# window
window = tk.Tk()
window.title("Event_binding")
window.geometry("600x500")

# Widgets

text = tk.Text(window)
text.pack()

entry = tk.Entry(window)
entry.pack()

button = tk.Button(window , text = "A button")
button.pack()

# Event
# TODO: window.bind(event , function)
# event = modifier-type-detail

def get_pos(event):
    print(f"Mouse position: {event.x},{event.y}")

# window.bind("<Alt-KeyPress-a>" , lambda event: print(event)) 
# button.bind("<Alt-KeyPress-a>" , lambda event : print(event)) 
# window.bind("<KeyPress>" , lambda event : print(f"A button pressed {event.char}")) 
# text.bind("<Motion>" , get_pos) # Only check cursor position on text box
# window.bind("<Motion>" , get_pos)

entry.bind("<FocusIn>" , lambda event : print("Entry field was selected"))
entry.bind("<FocusOut>" , lambda event : print("Entry field was unselected"))

# exercise

text.bind("<Shift - MouseWheel>" , lambda event : print("Mousewheel"))

# run 
window.mainloop()















































