import tkinter as tk
from tkinter import ttk

# Window
window = tk.Tk()
window.title("Frame and Parenting")
window.geometry("600x400")

# Frame
frame = ttk.Frame(window , width= 100 , height = 300 ,
                  borderwidth= 10 , 
                  relief= tk.GROOVE) # Since no widgets are defined
frame.pack_propagate(False) # TODO: To not follow the child
frame.pack(side= "left") 

# master setting

label = ttk.Label(frame , text= "Label")
label.pack() # FIXME: Frame makes its size according to th child

button = ttk.Button(frame , text= "Button")
button.pack()

label_2 = ttk.Label(window , text ="Button out of frame")
label_2.pack(side= "left") # TODO: Will be at top of window because frame.pack() is down

# Exercise
exercise_frame = ttk.Frame(window , width= 200 , height= 300 ,
                           borderwidth= 10 , relief= tk.GROOVE)
exercise_frame.propagate(False)

exercise_label = ttk.Label(exercise_frame , text= "Exercise_label")
exercise_label.pack()

exercise_button = ttk.Button(exercise_frame , text= "Exercise_Button")
exercise_button.pack()

exercise_entry = ttk.Entry(exercise_frame)
exercise_entry.pack()

exercise_frame.pack(side= "left")



# run
window.mainloop()










































