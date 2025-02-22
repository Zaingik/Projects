import tkinter as tk
from tkinter import ttk
from random import randint , choice

# Create a window
# TODO: There are three ways to create a scrollable window
# by canvas , by text or by treeview
 
window = tk.Tk()
window.title("Scrolling")
window.geometry("600x400")

# Entry widget
# canvas = tk.Canvas(window ,  background= "red" 
# ,                  scrollregion= (left, top , right , bottom)) 

# canvas = tk.Canvas(window ,  background= "white" , scrollregion= (0,0,2000,5000)) 
# canvas.create_line(0,0,2000,5000 , fill= "green" , width= 10)

# for i in range(100):
#     l = randint(0 , 2000)
#     t = randint(0 , 5000)
#     r = l + randint(10 , 500)
#     b = t + randint(10 , 500)
#     color = choice(("red" , "green" , "blue" , "yellow" , "orange"))

#     canvas.create_rectangle(l , t , r , b , fill= color)

# canvas.pack(expand= "True" , fill= "both")

# # mousewheel
# canvas.bind("<MouseWheel>", lambda event: canvas.yview_scroll(int(-1 * (event.delta / 40)), "units"))


# # scrollbar
# scrollbar_vertical = ttk.Scrollbar(window, orient="vertical" , command= canvas.yview)
# # TODO: To move canvas on screen in y direction
# canvas.configure(yscrollcommand= scrollbar_vertical.set)
# scrollbar_vertical.place(relx= 1 , rely= 0 , relheight= 1 , anchor="ne")

# # exercise :
# # create a horizontal scrollbar at the bottom and add 
# # an event of ctrl + mousewheel

# canvas.bind("<Control MouseWheel>",
#              lambda event: canvas.xview_scroll(int(-1 * (event.delta / 40)), "units"))


# scrollbar_horizontal = ttk.Scrollbar(window, orient="horizontal" , 
#                                      command= canvas.xview)
# # TODO: To move canvas on screen in x direction
# canvas.configure(xscrollcommand= scrollbar_horizontal.set)
# scrollbar_horizontal.place(relx= 0 , rely= 1 , relwidth= 1 , anchor="sw")



# text
# FIXME: By default it can be scrolled by mousewheel
# text = tk.Text(window)
# for i in range(1,200):
#     # text.insert(insert, text)

#     # 1 is the starting line and 0 is the character on the line
#     text.insert(f'{i}.0', f"text : {i} \n")
# text.pack(expand= "True" , fill= "both")


# scrollbar_text = ttk.Scrollbar(window, orient="vertical" , 
#                                      command= text.yview)

# text.configure(yscrollcommand= scrollbar_text.set)
# scrollbar_text.place(relx= 1 , rely= 0 , relheight= 1 , anchor="ne")

# treeview
table = ttk.Treeview(window , column = (1,2) , show= "headings")  
table.heading(1 , text= "First Name")
table.heading(2 , text= "Last Name")
first_names = ["Bob", "John", "Alice", "Smith", "Jane", "Michael", "Emily", "David", "Olivia", "William"]
last_names = ["Smith", "Johnson", "Brown", "Davis", "Garcia", "Martinez", "Wilson", "Taylor", "Anderson", "Moore"]

for i in range(100):
    table.insert(parent="" , index= 0 , values=(choice(first_names), choice(last_names)))
table.pack(expand= "True" , fill= "both")

scrollbar_table = ttk.Scrollbar(window, orient="vertical" , 
                                     command= table.yview)

table.configure(yscrollcommand= scrollbar_table.set)
scrollbar_table.place(relx= 1 , rely= 0 , relheight= 1 , anchor="ne")




#run 
window.mainloop()











































set