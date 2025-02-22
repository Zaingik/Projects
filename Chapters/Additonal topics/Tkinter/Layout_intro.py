import tkinter as tk
from tkinter import ttk

# Create a window
window = tk.Tk()
window.title("Layout intro")
window.geometry("600x400")

# Widgets
label_1 = ttk.Label(window , text= "Label_1" , background= "red")
label_2 = ttk.Label(window , text= "Label_2" , background= "blue")
label_3 = ttk.Label(window , text= "Label_2" , background= "green")

# pack
label_1.pack(side= "left" , 
             expand = True , # TODO: By default expand is False
             fill= "y" )
label_2.pack(side= "right" , 
             expand = True , # FIXME: When two labels are displayed window divided 50% each
             fill= "both" )

# Grid
# TODO: window.columnconfigure(index= , weight=)
# window.columnconfigure(0 , weight= 1)
# window.columnconfigure(1 , weight= 1)
# window.columnconfigure(2 , weight= 2)
# window.columnconfigure(1 , weight= 2)

# window.rowconfigure(0 , weight= 1)
# window.rowconfigure(1 , weight= 1)

# label_1.grid(row= 0, column= 0 , sticky= "nsew")
# label_2.grid(row= 1, column= 1 , columnspan= 2, # TODO: Span only in right direction 
#              sticky= "nsew")
# label_3.grid(row= 1, column= 0 , sticky= "nsew") # FIXME: nsew = North South East West

# Place
# label_1.place(x , y , width , height)
# label_1.place(x = 100 , y = 290 , # TODO: y is the top left corner of label_1. 
#               width = 45  , height = 20)
# # label_2.place(relx , rely , relwidth , relheight)
# label_2.place(relx= 0.5 , rely= 0.5 ,
#               relwidth= 1 , # FIXME: relwidth = North West by default but other can be chosen by anchor
#               anchor= "ne") # TODO: Decide the place of label opposite to anchor
              
# Run
window.mainloop()




























