import tkinter as tk
from tkinter import ttk

class App(tk.Tk):
    def __init__(self , title , geometry):

        # main setup
        super().__init__()
        self.title(title)
        self.geometry(f"{geometry[0]}x{geometry[1]}")
        self.minsize(geometry[0] , geometry[1])

        # widgets
        # TODO: menu_frame = ttk.frame instance of Menu
        
        self.menu_frame = Menu(self)
        self.main_frame = Main(self)
        # run
        self.mainloop()

class Menu(ttk.Frame):
    def __init__(self , parent):
        super().__init__(parent , relief= tk.GROOVE)
        # ttk.Label(self , background="yellow").pack(expand=True , fill="both")
        self.place(relx=0, rely=0, relwidth=0.3, relheight=1)
        self.create_widgets()

    def create_widgets(self):
        menu_button1 = ttk.Button(self , text="Button 1")
        menu_button2 = ttk.Button(self , text="Button 2")
        menu_button3 = ttk.Button(self , text="Button 3")

        menu_slider1 = ttk.Scale(self, orient="vertical")
        menu_slider2 = ttk.Scale(self, orient="vertical")


        toggle_frame = ttk.Frame(self , relief=tk.GROOVE)
        menu_toggle1 = ttk.Checkbutton(toggle_frame , text="Check 1")
        menu_toggle2 = ttk.Checkbutton(toggle_frame , text="Check 2")
        entry = ttk.Entry(toggle_frame)

         # Create layout
        self.columnconfigure((0,1,2) , weight=1 , uniform="a")
        self.rowconfigure((0,1,2,3,4) , weight=1 , uniform="a") 
        
        # Place widgets
        menu_button1.grid(row=0 , column=0 , sticky="nsew" , columnspan=2)
        menu_button2.grid(row=0 , column=2 , sticky="nsew")
        menu_button3.grid(row=1 , column=0 , sticky="nsew" , columnspan=3)
        menu_slider1.grid(row=2 , column=0 , sticky="nsew" , rowspan=2 , pady=20)
        menu_slider2.grid(row=2 , column=2 , sticky="nsew" , rowspan=2 , pady=20)

        toggle_frame.grid(row=4 , column=0 , columnspan=3 , sticky="nsew")
        menu_toggle1.pack(side="left" , expand=True)
        menu_toggle2.pack(side="left" , expand=True)

        # FIXME: entry widget can also be placed with one extra row by grid
        # entry.grid(row = 5, column=0 , columnspan=3 , sticky="nsew" , pady=20)
        entry.place(relx=0.5 , rely=0.75 , anchor="center")

class Main(ttk.Frame):
    def __init__(self , parent):
        super().__init__(parent , relief=tk.GROOVE)
        # ttk.Label(self , background="yellow").pack(expand=True , fill="both")
        self.place(relx=0.3, rely=0, relwidth=0.7, relheight=1)
        
        Entry(self , "Label 1" , "Button 1" , "red")
        Entry(self , "Label 2" , "Button 2" , "blue")

    #     self.create_widgets_main()

    # def create_widgets_main(self):

    #     entry_frame1 = ttk.Frame(self , relief=tk.GROOVE)
    #     main_label1 = ttk.Label(entry_frame1 , text="Label 1" , background = "red")
    #     main_button1 = ttk.Button(entry_frame1 , text="Button 1")

    #     entry_frame2 = ttk.Frame(self , relief=tk.GROOVE)
    #     main_label2 = ttk.Label(entry_frame2 , text="Label 2" , background = "blue")
    #     main_button2 = ttk.Button(entry_frame2 , text="Button 2")

    #     # Create layout
    #     entry_frame1.pack(side="left" ,expand=True , fill="both" , padx= 20 , pady= 20)
    #     entry_frame2.pack(side="left" ,expand=True , fill="both" , padx= 20 , pady= 20)

    #     main_label1.pack(expand=True , fill="both")
    #     main_button1.pack(expand=True , fill="both" , pady=10)


    #     main_label2.pack(expand=True , fill="both")
    #     main_button2.pack(expand=True , fill="both" , pady=10)

class Entry(ttk.Frame):
    def __init__(self , parent , label_text , button_text , label_background):
        super().__init__(parent , relief=tk.GROOVE)

        label = ttk.Label(self , text=label_text , background=label_background)
        button = ttk.Button(self , text=button_text)

        label.pack(expand=True , fill="both")
        button.pack(expand=True , fill="both" , pady=10)

        self.pack(side="left" ,expand=True , fill="both" , padx= 20 , pady= 20)



App("Classes based app" , (600,580))




































