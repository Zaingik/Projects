import tkinter as tk
from tkinter import ttk

# Create a window
window = tk.Tk()
window.title("More on a window")
# TODO: window.geometry("600x400+left+top")
# window.geometry("600x400+100+100")
window.iconbitmap("python.ico")

# Exercise
window_width = 700
window_height = 400

# Window Position
display_window_width = window.winfo_screenwidth()
display_window_height = window.winfo_screenheight()

# Center the window

left = int(display_window_width / 2 - window_width / 2)
top = int(display_window_height / 2 - window_height / 2)

window.geometry(f"{window_width}x{window_height}+{left}+{top}")
print(f"{window_width}x{window_height}+{left}+{top}")
# Window Sizes
window.minsize(200 , 100)
# window.maxsize(500 , 400)
# window.resizable(x , y)
# window.resizable(True , False)

# Screen Attributes
screen_width = window.winfo_screenwidth() # FIXME: Screen width
screen_height = window.winfo_screenheight() # Screen height
print(f"Screen width: {screen_width}, Screen height: {screen_height}")

# Window Attributes
# window.attributes("-alpha" , 1) # TODO: Window opacity
# window.attributes("-topmost" , True) 
window.attributes("-topmost" , False) 
# window.attributes("-disable" , False)  
# window.attributes("-fullscreen" , True)


# Security Event
window.bind("<Escape>" , lambda event : window.quit())

# Title bar 
# window.overrideredirect(True) # FIXME: Can not be resized here
# window.overrideredirect(False)
# grip = ttk.Sizegrip(window)
# grip.pack()
# grip.place(relx= 1.0 , rely= 1.0 , anchor= "se")# TODO: x and y from 0.0 to 1.0 
#FIXME: Sizebar can be considered as a little square south east at bottom right




# Run
window.mainloop()































