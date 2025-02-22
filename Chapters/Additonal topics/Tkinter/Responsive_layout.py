import tkinter as tk
from tkinter import ttk

class App(tk.Tk):
    def __init__(self, title, start_size):
        super().__init__()
        self.title(title)
        self.geometry(f"{start_size[0]}x{start_size[1]}")

        self.minsize(start_size[0], start_size[1])
    
        # Initialize the frame attribute
        self.frame = tk.Frame(self)
        self.frame.pack(expand= "True" , fill= "both")

        # Setup size notifier for responsive layouts
        SizeNotifier(self, {500: self.create_medium_layout,
                             300: self.create_small_layout , 
                             700 : self.create_large_layout})

        self.create_small_layout()  # Initial layout
        self.create_medium_layout()  # Another layout for demonstration
        self.create_large_layout() 

        self.mainloop()

    def create_small_layout(self):
        # Remove previous frame if it exists
        self.frame.pack_forget()
        # To make frame work independently 
        self.frame = ttk.Frame(self)  # Create a new frame
        label_1 = ttk.Label(self.frame, text="Label 1", background="red")
        label_2 = ttk.Label(self.frame, text="Label 2", background="blue")
        label_3 = ttk.Label(self.frame, text="Label 3", background="green")
        label_4 = ttk.Label(self.frame, text="Label 4", background="yellow")

        label_1.pack(expand="True", fill="both", padx=10, pady=5)
        label_2.pack(expand="True", fill="both", padx=10, pady=5)
        label_3.pack(expand="True", fill="both", padx=10, pady=5)
        label_4.pack(expand="True", fill="both", padx=10, pady=5)

        self.frame.pack(expand="True", fill="both")

    def create_medium_layout(self):
        # Remove previous frame if it exists
        self.frame.pack_forget()

        # To make frame work independently 
        self.frame = ttk.Frame(self)  # Create a new frame
        self.frame.columnconfigure((0, 1), weight=1, uniform="a")
        self.frame.rowconfigure((0, 1), weight=1, uniform="a")

#** FIXME: The problem is because when changing window size the 
# grid of label calls checksize which again calls the function 
# create small or medium layout so loop repeats so tkinter gets 
# confused **
        
        label_1 = ttk.Label(self.frame, text="Label 1", background="red")
        label_2 = ttk.Label(self.frame, text="Label 2", background="blue")
        label_3 = ttk.Label(self.frame, text="Label 3", background="green")
        label_4 = ttk.Label(self.frame, text="Label 4", background="yellow")

        label_1.grid(column=0, row=0, sticky="nsew", padx=10, pady=10)
        label_2.grid(column=1, row=0, sticky="nsew", padx=10, pady=10)
        label_3.grid(column=0, row=1, sticky="nsew", padx=10, pady=10)
        label_4.grid(column=1, row=1, sticky="nsew", padx=10, pady=10)

        self.frame.pack(expand="True", fill="both")

    def create_large_layout(self):
        # Remove previous frame if it exists
        self.frame.pack_forget()

        self.frame = ttk.Frame(self)
        self.frame.columnconfigure((0, 1, 2 , 3), weight=1, uniform="a")
        self.frame.rowconfigure(0, weight=1, uniform="a")

        label_1 = ttk.Label(self.frame, text="Label 1", background="red")
        label_2 = ttk.Label(self.frame, text="Label 2", background="blue")
        label_3 = ttk.Label(self.frame, text="Label 3", background="green")
        label_4 = ttk.Label(self.frame, text="Label 4", background="yellow")
        
        label_1.grid(row= 0 , column= 0 , sticky= " nsew" , padx=10, pady=10)
        label_2.grid(row= 0 , column= 1 , sticky= "nsew" , padx=10, pady=10)
        label_3.grid(row= 0 , column= 2 , sticky= "nsew" , padx=10, pady=10)
        label_4.grid(row= 0 , column= 3 , sticky= "nsew" , padx=10, pady=10)

        self.frame.pack(expand="True", fill="both")


class SizeNotifier:
    def __init__(self, window, size_dict):
        self.window = window
        self.size_dict = {key: value for key, value in sorted(size_dict.items())}
        
        self.current_min_size = None
        self.window.bind("<Configure>", self.check_size)

    def check_size(self, event):
        if event.widget == self.window:
            window_width = event.width
            checked_size = None

            for min_size in self.size_dict:
                delta = window_width - min_size
                if delta >= 0:
# Checked_size is used to determine when the size 
# is crossed or not and delta takes the smallest value from 
# to minsize. .
                    checked_size = min_size

            if checked_size != self.current_min_size:

# Current_min_size finds what the size is.
                self.current_min_size = checked_size
                self.size_dict[self.current_min_size]()  # Call the function for the current layout

App("Responsive Layout", (400, 300))
