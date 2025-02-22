import tkinter as tk
from tkinter import ttk
from tkinter import scrolledtext

# Create a window

window = tk.Tk()
window.title("Sliders")

# Sliders
# FIXME: By default orient is horizontal
scale_float = tk.DoubleVar(value= 15) # Stores floating point values
scale = ttk.Scale(window , # Scale value from 0 to 1 
                  command= lambda value : progress.stop() ,
                  from_= 0, to = 25 ,
                  length= 300 ,
                  orient = "horizontal" ,
                  variable= scale_float)
scale.pack()

# progress bar
# TODO: By default mode is determinate
progress = ttk.Progressbar(window , 
                           variable= scale_float , 
                           maximum= 25 ,
                           orient= "horizontal" ,
                           mode= "indeterminate" ,
                           length= 200)
progress.pack()

progress.start(1000) # By 1000 progress bar will be in miliseconds

# Scrolledtext
scrolled_text = scrolledtext.ScrolledText(window ,
                                          width = 100 ,
                                          height = 3)
scrolled_text.pack()

# Exercise

exercise_int = tk.IntVar()
exercise_progress = ttk.Progressbar(window , 
                                    orient = "vertical" , 
                                    variable = exercise_int)
exercise_progress.pack() # TODO: Initially progress bar is from 0 to 100
exercise_progress.start()
label = ttk.Label(window , textvariable = exercise_int , text= exercise_progress)
label.pack()

exercise_scale = ttk.Scale(window , variable= exercise_int , 
                           from_= 0 , to= 100)
exercise_scale.pack()




# Run
window.mainloop()































