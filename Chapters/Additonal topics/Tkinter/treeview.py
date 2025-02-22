import tkinter as tk
from tkinter import ttk
import random
from random import choice
# Create a window

window = tk.Tk()
window.title("Treeview")
window.geometry("600x400")

# data
first_names = [
    "Michael", "Emma", "James", "Olivia", "William", 
    "Sophia", "Alexander", "Isabella", "Benjamin", "Charlotte"
]

last_names = [
    "Johnson", "Brown", "Smith", "Davis", "Garcia", 
    "Martinez", "Wilson", "Taylor", "Anderson", "Moore"
]

# Treeview
# Not using show a column for treeview structure is shown 
# By using show treeview structure is hidden and all data can be stored
table = ttk.Treeview(window , column = (0 , 1 , 2) ,
                     show= "headings")
table.heading(0 , text="First Name")
table.heading(1 , text="Last Name")
table.heading(2 , text="Mail Address")
table.pack(fill= "both" , expand = True)

# Insert value in table


for i in range(100):
    first_name = choice(first_names)
    last_name = choice(last_names)
    email = f"{first_name}{last_name}@{random.choice(['gmail.com', 'yahoo.com', 'hotmail.com'])}"
    data = (first_name , last_name , email)
    table.insert(parent= "", index= 0, values=data)

# Add some extra rows at the end of the table
table.insert(parent= "", index= tk.END, values= ("XXX" , "YYYY" , "ZZZZ"))

table.insert(parent="" , index= 0 , values= ("Zain", "Shahbaz", "zaingik@gmail.com"))
# events
def item_select(_):
    # print("Item selected:", table.selection())
    for i in table.selection():
        # print(table.item(i)["values"])
        # item is selected and its index is equal to i
        first_name = table.item(i)["values"][0]
        last_name = table.item(i)["values"][1]
        mail = table.item(i)["values"][2]
        print(f"First Name: {first_name}, Last Name: {last_name}, Mail: {mail}")

table.bind("<<TreeviewSelect>>" , item_select)

# Delete item
def delete_items(_): # _ for parameter we are not concering about..
    for i in table.selection():
        table.delete(i)

table.bind("<Delete>", delete_items)


# Run
window.mainloop()






















