import tkinter as tk
from tkinter import ttk

# Create a window
window = tk.Tk()
window.title("Menu")
window.geometry("600x400")

# Menu

# FIXME: Create first menu that can be by tk and ttk 
menu = tk.Menu(window)

# File Menu
File_Menu = tk.Menu(menu , tearoff= False) # Remove the default dash behavior
# TODO: By default tearoff is True

# Submenu

File_Menu.add_command(label="New", command=lambda: print("New File"))
File_Menu.add_separator() # Separator
File_Menu.add_command(label="Open", command=lambda: print("Open File"))
File_Menu.add_command(label="Save", command=lambda: print("Save File"))

menu.add_cascade(label= "File" , menu = File_Menu)

# Edit Menu

Edit_Menu = tk.Menu(menu , tearoff= False)

Edit_Menu.add_command(label="Undo", command=lambda: print("Undo"))
Edit_Menu.add_separator()
Edit_Menu.add_command(label="Redo", command=lambda: print("Redo"))
menu.add_cascade(label= "Edit" , menu = Edit_Menu)


# Help Menu
Help_Menu = tk.Menu(menu , tearoff= False)
Help_Menu.add_command(label="About", command=lambda: print(help_string.get()))

Help_Menu.add_separator() 
help_string = tk.StringVar() # Default check is off
Help_Menu.add_checkbutton(label="check" , onvalue= "on" ,
                          offvalue= "off", variable= help_string)

# FIXME: menu by ttk does not require a cascade the parent one is only to cascade 
menu.add_cascade(label= "Help" , menu = Help_Menu)

window.configure(menu = menu)

# Menu button 
menu_button = ttk.Menubutton(window , text = "Menu Button")
menu_button.pack()

button_sub_menu = tk.Menu(menu_button , tearoff= False)
# TODO: Add sub menu to display in the second menu you created here
button_sub_menu.add_command(label="Get", command=lambda: print(sub_menu_string.get()))

sub_menu_string = tk.StringVar()
button_sub_menu.add_checkbutton(label="check", onvalue= "on" ,
                            offvalue= "off" ,
                            variable= sub_menu_string)
button_sub_menu.add_separator()

# TODO: Last menu here after equal in which you want to create a menu
# menu_button.configure(menu = button_sub_menu) 
menu_button["menu"] = button_sub_menu

# Exercise
exercise_menu = tk.Menu(menu , tearoff = False) # Take already existing menu
exercise_menu.add_command(label="New", command=lambda: print("New Exercise"))
menu.add_cascade(label= "Exercise" , menu= exercise_menu)
# FIXME: Configure come only once in a menu block

exercise_sub_menu = tk.Menu(menu , tearoff = False) # Take existing menu
exercise_sub_menu.add_command(label="New ", command=lambda: print("New Exercise"))
# Cascade shows the one menu in which to add the child menu 
exercise_menu.add_cascade(label= "More", menu= exercise_sub_menu)
# TODO: In cascading parent menu.then the child in which to add 



# Run
window.mainloop()






































