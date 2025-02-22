import tkinter as tk
from tkinter import ttk

# Window
window = tk.Tk()
window.title("Buttons")
window.geometry("600x400")

# Function 

def button_func():
    print("A basic button")
    print(radio_var.get())
    print(check_var.get())

button_string = tk.StringVar(value= "A button with string variable")
button = ttk.Button(window , text= "A Simple Button",
                    command= button_func ,
                    textvariable= button_string)
button.pack()

# CheckBox

# check_var = tk.BooleanVar()
check_var = tk.IntVar(value= 5) # To store an check the value of variable check we need tkinter variable 
check_1 = ttk.Checkbutton(window , 
                        text="Check Box 1" ,
                        command= lambda : check_var.get()  ,
                        variable= check_var, onvalue= 11 ,
                        offvalue= 5) 
check_1.pack()

check_2 = ttk.Checkbutton(window , 
                        text="Check Box 2" , # TODO: Default ticked
                        command= lambda : check_var.set(5)) # Check_box 1 is not ticked any more as  
check_2.pack()

# Radiobutton

radio_var = tk.StringVar() # To store an value of radiobutton variable we need tkinter variable
radio_1 = ttk.Radiobutton(window ,
                          text = "Radio_button 1" ,
                          value = 1 ,
                          command= lambda : print(radio_var.get()),
                          variable= radio_var)
radio_1.pack()

# In default they are on due to same value
radio_2 = ttk.Radiobutton(window ,
                          text = "Radio_button 2" ,
                          value = 1 , # Both selected because of same value
                          variable= radio_var)
radio_2.pack()

# Exercise
def radio_func():
    print(check_bool.get())
    check_bool.set(False)

def check_func():
    print(radio_string.get())


# data
radio_string = tk.StringVar()
check_bool = tk.BooleanVar()


# Widgets
exercise_radio1 = ttk.Radiobutton(window , text = "Radio A" ,
                                   value= "A" ,
                                   command= radio_func , 
                                   variable= radio_string)
exercise_radio2 =  ttk.Radiobutton(window , text = "Radio B" ,
                                   value= "B" ,
                                   command= radio_func , 
                                   variable= radio_string)
exercise_check = ttk.Checkbutton(window , text = "Exercise_check" ,
                                 variable= check_bool ,
                                 command= check_func)


# Layout
exercise_radio1.pack()
exercise_radio2.pack()
exercise_check.pack()


window.mainloop()

























