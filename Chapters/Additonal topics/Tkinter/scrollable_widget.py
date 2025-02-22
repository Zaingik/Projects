import tkinter as tk
from tkinter import ttk
from random import randint , choice

class ListFrame(ttk.Frame):
    def __init__(self , parent , text_data , item_height):
        super().__init__(master= parent , relief= tk.GROOVE)
        self.pack(expand= "True" , fill= "both")

# Widget data as attributes
        self.text_data = text_data
        self.item_number = len(text_data)
        self.list_height = (self.item_number * item_height)


        # canvas
        self.canvas = tk.Canvas(self ,
                                background= "red" , 
                                scrollregion= (0,0,self.winfo_width(),self.list_height))
        self.canvas.pack(expand= "True" , fill= "both") 
    
# display frame

# Frame not packed as canvas is packed
# Inner frame is used to display widgets

        self.frame = ttk.Frame(self , relief= tk.GROOVE)

        

        # label = ttk.Label(self.frame ,text= "A label")
        # label.pack()

# By default winfo_width() = 1 so labels are packed at left with width 1

        # self.canvas.create_window((0,0) , window= self.frame , anchor= "nw",
        #                           width = self.winfo_width() ,
        #                           height= self.list_height)
        
        self.canvas.bind_all("<MouseWheel>",
             lambda event: self.canvas.yview_scroll(int(-1 * (event.delta / 40)) , "units"))
        self.bind("<Configure>" , self.update_size)
        
        # # scrollbar
        self.scrollbar_vertical = ttk.Scrollbar(window, orient="vertical" ,
                                           command= self.canvas.yview)
        # TODO: To move canvas on screen in y direction
        self.canvas.configure(yscrollcommand= self.scrollbar_vertical.set)
        self.scrollbar_vertical.place(relx= 1 , rely= 0 , relheight= 1 , 
                                      anchor="ne")
 

        
        for index , item in enumerate(self.text_data):
            self.create_item(index, item)

        # Create the widgets when we resize the window 
        # Update size can resize the widgets  upto the total widgets size to
        # a specific size
    def update_size(self , event):
        if self.list_height > self.winfo_height():
            height = self.list_height
            self.canvas.bind_all("<MouseWheel>",
            lambda event: self.canvas.yview_scroll(int(-1 * (event.delta / 40)) , "units"))
            # Get the height of the widgets streched
        else:
            height = self.winfo_height()
            self.canvas.unbind_all("<MouseWheel>")
            self.scrollbar.place_forget()

        self.canvas.create_window((0,0) , window= self.frame , anchor= "nw",
                                  width = self.winfo_width() ,
                                  height= height)
            


        # TODO: Working only on canvas not its children for it use canvas.bind_all
        # self.canvas.bind_all("<MouseWheel>",
        #      lambda event: print(event))
        
        
        
    def create_item(self , index , item):
        frame = ttk.Frame(self.frame , relief= tk.GROOVE)
        frame.pack(expand= "True" , fill= "both" , padx= 4 , pady= 10)

        # grid layout
        frame.rowconfigure(0 , weight= 1)
        frame.columnconfigure((0,1,2,3,4) , weight= 1 , uniform= "a")

        label_1 = ttk.Label(frame, text= f"#{index}")
        label_2 = ttk.Label(frame, text= f"{item[0]}")
        button_1 = ttk.Button(frame, text= f"{item[1]}")

        label_1.grid(row= 0 , column= 0 , sticky= "nsew")
        label_2.grid(row= 0 , column= 1 , sticky= "nsew")
        button_1.grid(row= 0 , column= 2 , sticky= "nsew" , columnspan= 3)




# Create a window

window = tk.Tk()
window.title("Scrollable widgets")
window.geometry("500x400")
text_list = [("label" , "Button") , ("Text" , "Click") ,
             ("Third" , "Select") , ("label_1" , "Button") ,
             ("label_2" , "Button") ]

# Create a ListFrame instance
ListFrame(window , text_list , 100) 

# Canvas widget
# canvas = tk.Canvas(window , background= "white")

# # canvas.create_window(pos , window)
# canvas.create_window((20,50) , window = ttk.Label(canvas ,
#                      text= "A Label"))

# canvas.pack(expand= "True" , fill= "both")

window.mainloop()






































































