import tkinter as tk
from tkinter import ttk

def create_segment(parent, label_text, button_text):
    frame = ttk.Frame(master= parent)
    frame.rowconfigure(0, weight=1)
    frame.columnconfigure((0,1,2), weight=1 , uniform="a")

    label = ttk.Label(frame, text=label_text)
    label.grid(row=0, column=0, sticky="nsew")
    button = ttk.Button(frame, text=button_text)
    button.grid(row=0, column=1, sticky="nsew")

    frame = frame.pack(expand=True, fill="both" , padx= 10 , pady= 10)

    return frame



class Segment(ttk.Frame):
    def __init__(self, parent, label_text, button_text , exercise_text):
        super().__init__(master=parent)

# grid layout
        self.rowconfigure(0, weight=1)
        self.columnconfigure((0,1,2), weight=1 , uniform="a")
        ttk.Label(self, text=label_text).grid(row=0, column=0 , sticky="nsew")
        ttk.Button(self, text=button_text).grid(row=0, column=1 ,  sticky="nsew")
        
        # As grid layout is used, the frame is returned
        # because its function widgets used in third block
        self.create_exercise_box(exercise_text).grid(row=0, column=2 , sticky="nsew")


        # pack layout of frame
        self.pack(expand=True, fill="both" , padx= 20 , pady= 20)

    def create_exercise_box(self , button_text):
        exercise_frame = ttk.Frame(self)
        ttk.Entry(exercise_frame).pack(expand=True, fill="both")
        ttk.Button(exercise_frame, text=button_text).pack(expand=True, fill="both")
        return exercise_frame
            

window = tk.Tk()
window.title("Widgets and return")
window.geometry("400x500")


# Widgets

# create_segment(window, "Label", "Button")
# create_segment(window, "Label", "Button")
# create_segment(window, "Test", "Click")
# create_segment(window, "Hello", "Test")
# create_segment(window, "Launch", "Bye")
# create_segment(window, "Last one", "Exit")

Segment(window, "Label", "Button" , "Style")
Segment(window, "Test", "Click" , "Style")
Segment(window, "Hello", "Test" , "Style")
Segment(window, "Launch", "Bye" , "Style")
Segment(window, "Last one", "Exit" , "Style")

window.mainloop()




































