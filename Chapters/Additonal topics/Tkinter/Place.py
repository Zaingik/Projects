import tkinter as tk
from tkinter import ttk

window = tk.Tk()
window.title("Place")
window.geometry("400x580")

# Widgets
label_1 = ttk.Label(window, text="Label 1", background="red")
label_2 = ttk.Label(window, text="Label 2", background="blue")
label_3 = ttk.Label(window, text="Label 3", background="green")
button = ttk.Button(window, text="Button")

# Layout
label_1.place(x=300, y=100, width=100, height=200)
# Relative positioning is used by 90% and affected by the window resizing
label_2.place(relx=0.2, rely=0.1, relwidth=0.4, relheight=0.5)

# To convert relative to absolute, use 400 * 0.2 = 80 and 600 * 0.1 = 60
# To convert relative to absolute, use 400 * 0.4 = 160 and 600 * 0.5 = 300
label_3.place(x=80 , y=60 , width=160, height=300)
button.place(relx = 1, rely=1, anchor="se")


# frame
frame = ttk.Frame(window , relief=tk.GROOVE)
frame_label = ttk.Label(frame, text="Frame Label" , background="yellow")
frame_button = ttk.Button(frame, text="Frame Button")

# Layout
frame.place(relx=0 , rely=0 , relwidth=0.3, relheight=1)
# TODO: relwidth = 1 so it will take the full width of the frame
frame_label.place(relx=0 , rely=0 , relwidth=1, relheight=0.5)
frame_button.place(relx=0 , rely=0.5 , relwidth=1, relheight=0.5)

# exercise
exercise_label = ttk.Label(window, text="Exercise" , background="orange")
exercise_label.place(relx = 0.5 , rely=0.5 , anchor="center" ,
                     relwidth=0.5, height=200)


window.mainloop()












































