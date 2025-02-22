import tkinter as tk
from tkinter import ttk

# Create a window
window = tk.Tk()
window.title("Pack Parenting")
window.geometry("400x600")

# Widgets
# Top Frame
top_frame = ttk.Frame(window , relief= tk.GROOVE) 
label_1 = ttk.Label(top_frame , text= "First Label" , background = "red")
label_2 = ttk.Label(top_frame , text= "Second Label" , background = "blue")

label_3 = ttk.Label(window , text= "Third Label" , background = "green")

# Bottom Frame
bottom_frame = ttk.Frame(window , relief= tk.GROOVE) 
label_4 = ttk.Label(bottom_frame , text= "Last of the Label" , background ="yellow")
button_1 = ttk.Button(bottom_frame , text= "Button 1")
button_2 = ttk.Button(bottom_frame , text= "Button 2")   

# Pack Parenting

# Pack only works in one direction
# Top Layout
""" FIXME: Pack only tells how much the widgets can occupy the space but for will
occupy we use fit"""
label_1.pack(side= "left" , expand= "True"  , fill="both") # TODO: All it depends on the frame when to expand and fill
label_2.pack(side= "left" , expand= "True"  , fill="both")
# FIXME: It all depends on the frame so it also decide the third one
top_frame.pack(expand= "True" , fill="both") 
""" TODO: Frame only width as the 
widest widgets and the frame will occupy the whole window when expand is True"""

# Middle Layout
label_3.pack(expand = "True") 
"""By expand of label_3 tkinter divide the window into two parts"""


# Bottom Layout
button_1.pack(side= "left" , expand= "True" , fill= "both") # Expand tells that the label length 
label_4.pack(side= "left" , expand= "True" , fill= "both")
button_2.pack(side= "left" , expand= "True" , fill= "both")
bottom_frame.pack(expand= "True" , fill= "both" , padx = 20 , pady= 20) # It chooses detail for the widget on frame


# 3 Button Frame
exercise_frame = ttk.Frame(bottom_frame , relief= tk.GROOVE)
button_3 = ttk.Button(exercise_frame, text= "Button 3")
button_4 = ttk.Button(exercise_frame, text= "Button 4")
button_5 = ttk.Button(exercise_frame, text= "Button 5")


"""TODO: You always create layout in one direction but some items has the frame that 
have their own layout""" 

# 3 Button Layout
# Exercise

button_3.pack(side= "top" , expand= "True" , fill= "both")
button_4.pack(side= "top" , expand= "True" , fill= "both")
button_5.pack(side= "top" , expand= "True" , fill= "both")
exercise_frame.pack(side= "left" , expand= "True" , fill= "both") 

""" FIXME: New frame to decide the the layout of the 3 buttons inside of the frame"""

# Run
window.mainloop()




































