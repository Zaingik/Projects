import tkinter as tk
from tkinter import ttk 

# Window
window = tk.Tk()
window.geometry("600x400")
window.title("Combo and Spin")

# ComboBox

items = ("Icecream", "Pizza", "Burger")
food_string = tk.StringVar(value= items[0])
combo = ttk.Combobox(window , textvariable= food_string)
combo["values"] = items
# combo.configure(values = items)
combo.pack()

# events

combo.bind("<<ComboboxSelected>>" , 
           lambda event : combo_label.configure(text= f"Selected text : {food_string.get()}"))
combo_label = ttk.Label(window , text= "label") # label do not have set
combo_label.pack()

# Spinbox
numbers = (1, 2, 3)
spin_int = tk.IntVar(value= 12)
spin = ttk.Spinbox(window , 
                   from_= 3 , to = 20 , 
                   increment= 2 ,
                   command= lambda : print(spin_int.get()) ,
                   textvariable= spin_int) # After 19 increment to 2 not work
# spin["values"] = numbers # Used less because difficult for more values
spin.bind("<<Increment>>" , lambda event: print("up"))
spin.bind("<<Decrement>>" , lambda event: print("down"))
# TODO: Give the value of the spinbox at the time of increment and decrement
spin.pack()


# exercise
ex_numbers = ("A" , "B" , "C" , "D" , "E")
exercise_spin_string = tk.StringVar(value= ex_numbers[0])
exercise_spin = ttk.Spinbox(window ,
                            textvariable= exercise_spin_string ,
                            values= ex_numbers)

# exercise_spin["values"] = ex_numbers # Same thing
exercise_spin.bind("<<Decrement>>" , lambda event: print(exercise_spin_string.get()))
# FIXME: Give the value of the spinbox at the time of previous value decrement
exercise_spin.pack()
# Run
window.mainloop()
































