import tkinter as tk
from tkinter import ttk

window = tk.Tk()
window.title("Stacking Order")
window.geometry("400x400")

# Widgets
# label_2 at the top of label_1 but if we change the order of the labels then
# label_1 will be at the top of label_2 regardless of the order of the labels by place()
label_1 = ttk.Label(window, text="Label 1", background="red")
label_2 = ttk.Label(window, text="Label 2", background="green")
label_3 = ttk.Label(window, text="Label 3", background="blue")

# label_1.lift()
# label_2.lower()

# Both lift and tkraise will do the same thing
# Due to above This when label_1 is raised it will be above label_2
button_1 = ttk.Button(window, text="raise Label 1" ,
                       command= lambda : label_1.tkraise(aboveThis=label_2))
button_2 = ttk.Button(window, text="raise Label 2" ,
                       command= lambda : label_2.lift())
button_3 = ttk.Button(window, text="raise Label 3" ,
                       command=lambda : label_3.lift())

# Layout
# exercise
label_1.place(x=50, y=100, width=200, height=150)
label_2.place(x=150, y=60, width=140, height=100)
label_3.place(x=20, y=80, width=180, height=100)

button_1.place(relx=0.8, rely=1, anchor="se")
button_2.place(relx=1, rely=1, anchor="se")
button_3.place(relx=0.6, rely=1, anchor="se")

window.mainloop()









































