import tkinter as tk
from tkinter import ttk

window = tk.Tk()
# 400 an 300 are in pixels
window.geometry("400x300")

# Widgets
label_1 = ttk.Label(window, text="Label 1", background="red")
# FIXME: 50 is the width of the label which means 50 characters
label_2 = ttk.Label(window, text="Label 2", background="green" , width= 50)

# pack()
# label_1.pack()
# TODO: Will follow bulit in rules
# label_2.pack(fill="x")

# Grid
window.columnconfigure((0 , 1), weight=1 , uniform= "a")
window.rowconfigure((0 , 1), weight=1 , uniform= "a")

label_1.grid(row=0 , column=0)
# FIXME: Will follow bulit in rules
label_2.grid(row=1 , column=0 , sticky="nsew")

window.mainloop()

































