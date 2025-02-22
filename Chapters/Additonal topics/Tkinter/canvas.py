import tkinter as tk
from tkinter import ttk # Not required for canvas

# window
window = tk.Tk()
window.title("Canvas")
window.geometry("600x400")

# canvas
canvas = tk.Canvas(window , bg = "white")
canvas.pack()

# create rectangle
# # rectangle = canvas.create_rectangle((left, top, right, bottom)) in pixels
# # Width is boarder width and dash is 1 for size and 2 for gap which is twice the boarder width
# # outline is boarder color
# rectangle = canvas.create_rectangle((100, 100, 300, 200) , 
#                                     fill= "red" ,
#                                     width= 10 ,
#                                     dash= (1,2,1,1) ,
#                                     outline= "brown")
# canvas.create_line((start_x , start_y , end_x , end_y))
# canvas.create_line((20 , 0 , 10 , 100) , fill= "green")

# # canvas.create_oval((left , right, top , bottom))
# canvas.create_oval((200 , 10 , 100 , 100) , fill= "blue")

# # canvas.create_polygon((x1,y1 , x2 , y2 , x3 , y3))
# # canvas.create_polygon((0,0 , 100,99 , 200,50 , 200,-60) , fill= "violet")

# # By default the start is 0 and the extent is 90 and style is pieslice
# # Count anticlockwise coordinates
# canvas.create_arc((200 , 10 , 100 , 100) , fill= "red" , 
#                   start= 45, 
#                   extent= 140 ,
#                   style = tk.CHORD ,
#                   outline= "grey" ,
#                   width= 5)
# # Chord makes semi-circle rest excluded
# The other style is arc which makes a semi circle at just outline

# canvas.create_text((100 , 100) , text= "a text" , fill= "orange" , width= 10)

# canvas.create_window((150 , 100) , window = ttk.Button(window , text= "This is a text in canvas"))
# TODO: This window is different from the main window

def draw_on_canvas(event):
    x =  event.x
    y =  event.y
    canvas.create_oval(x - brush_size/2 , y - brush_size/2 ,
                       x + brush_size/2 , y + brush_size/2 ,
                       fill= "black" , width= 10)

def brush_size_adjust(event):
    global brush_size
    if event.delta < 0:
        brush_size += 2

    else:
        brush_size -= 2
    
    
    brush_size = max(0 , min(brush_size , 50)) # It takes max value of 50 and min value of of 0 
# In max we check min value and in min we check max value

brush_size = 1
canvas.bind("<Motion>" , draw_on_canvas)
canvas.bind("<MouseWheel>" , brush_size_adjust)

# run 
window.mainloop()












































