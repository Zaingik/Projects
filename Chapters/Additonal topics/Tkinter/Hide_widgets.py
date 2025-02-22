import tkinter as tk
from tkinter import ttk

# Create a window
window = tk.Tk()

window.title("Hide Widgets")
window.geometry("600x400")

# place
# def toggle_label_place():
#     global label_visible
#     if label_visible:
#         label.place_forget()
#         label_visible = False
#     else:
#         label_visible = True
#         label.place(relx=0.5 , rely=0.5 , anchor="center")

# button = ttk.Button(window , text= "toggle label" , command = toggle_label_place)
# button.place(x=10 , y=10)

# label_visible = True
# label = ttk.Label(window , text= "Label")
# label.place(relx=0.5 , rely=0.5 , anchor="center")


# grid
# def toggle_label_grid():
#     global label_visible
#     if label_visible:
#         label.grid_remove()
#         label_visible = False
#     else:
#         label_visible = True
#         label.grid(row=0 , column=1)

# window.columnconfigure((0,1) , weight=1 , uniform="a")
# window.rowconfigure(0 , weight=1 , uniform="a")

# button = ttk.Button(window , text= "toggle label" , command = toggle_label_grid)
# button.grid(row=0 , column=0)

# label_visible = True
# label = ttk.Label(window , text= "Label")
# label.grid(row=0 , column=1)

# pack
def toggle_label_pack():
    global label_visible
    if label_visible:
        label.pack_forget()
        label_visible = False
        frame.pack(expand=True , before=button)
    else:
        frame.pack_forget()
        label_visible = True
        label.pack(expand=True , before=button)

        
label_visible = True
label = ttk.Label(window , text= "Label")
label.pack(expand=True)

button = ttk.Button(window , text= "toggle label" , command = toggle_label_pack)
button.pack()

frame = ttk.Frame(window , relief= tk.GROOVE)


# Run
window.mainloop()




























