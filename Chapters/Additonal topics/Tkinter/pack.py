import tkinter as tk
from tkinter import ttk

# Create a window

window = tk.Tk()
window.title("Pack")
window.geometry("400x600")

# Widgets

label_1 = ttk.Label(window, text="Label 1" , background= "blue")
label_2 = ttk.Label(window, text="Label 2" , background= "white")
label_3 = ttk.Label(window, text="Label 3" , background= "green")
button = ttk.Button(window, text= "Button")

# pack()
# TODO: Top to bottom by default
# FIXME: For top to bottom by max width is taken but in left to right max height is taken

# label_1.pack(side= "top" , expand = True , fill= "both")
# label_2.pack(side= "top" , expand = False , fill= "x")
# label_3.pack(side= "top" , expand = False  , fill= "y")
# button.pack(side= "top" , expand = True , fill= "both")


# Exercise

label_1 = ttk.Label(window, text="First Label" , background= "red")
label_2 = ttk.Label(window, text="Label 2" , background= "blue")
label_3 = ttk.Label(window, text="Last of the label" , background= "green")
button = ttk.Button(window, text= "Button")


# TODO: Mostly use padx and pady and no use of ipadx and ipady if you understand expand and fill
# FIXME: pad x and pady give space between widgets and ipadx and ipady give space between widgets and its text
# # label_1.pack(side= "top" , expand = False , fill= "x" , ipady= 50 , padx= 100)
# label_2.pack(side= "top" , expand = True , fill= "both")
# label_3.pack(side= "top" , expand = True  , fill= "both")
# button.pack(side= "top" , expand = False , fill= "x")

# FIXME: First one gets the priority and expands vertically more than other
# label_1.pack(side= "left" , expand = True , fill= "both")
# label_2.pack(side= "top" , expand = True , fill= "both")
# label_3.pack(side= "top" , expand = True  , fill= "both")
# button.pack(side= "top" , expand = True , fill= "both")

# Exercise
# TODO: But in priority for top max height is taken but in left max width is taken
label_1.pack(side= "top" , expand = True  , fill= "both" , padx = 10 , pady= 10)
label_2.pack(side= "left" , expand = True , fill= "both")
label_3.pack(side= "top" , expand = True  , fill= "both")
button.pack(side= "top" , expand = True , fill= "both")

""" FIXME: As three top so window divide in three dimensions as two other widgets 
in top first expand it as long as it can but upto second top widget as there is no
other widget with side as left so it will take max width and its height is upto two
 other widgets in top so it will take max height as well"""




# Run
window.mainloop()


























