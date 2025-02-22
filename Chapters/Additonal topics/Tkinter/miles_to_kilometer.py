import tkinter as tk  # Basic logic
import ttkbootstrap as ttk  # Enhanced styling and widgets

def convert():
    miles_input = entry_int.get()
    km_output = miles_input * 1.61
    output_string.set(f"{km_output:.2f}")  # Set output with 2 decimal places

# Create window
window = ttk.Window(themename="journal")
window.title("Demo")
window.geometry("480x210")

# Title
title_label = ttk.Label(
    master=window,
    text="Miles to Kilometers",
    font="Calibri 24 bold"
)
title_label.pack()

# Input field
input_frame = ttk.Frame(master=window)  # Frame for entry and button
entry_int = tk.IntVar()  # Variable for entry field
entry = ttk.Entry(master=input_frame, textvariable=entry_int)
button = ttk.Button(master=input_frame, text="Convert", command=convert)

input_frame.pack(pady=10)
entry.pack(side="left", padx=2)
button.pack(side="left", padx=2)

# Output field
output_string = tk.StringVar()
output_label = ttk.Label(
    master=window,
    text="Output",
    font="Calibri 24",
    textvariable=output_string
)
output_label.pack(pady=0.5)

# Run the application
window.mainloop()
