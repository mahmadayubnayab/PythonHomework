# Mouse drawing pad
# practical lab 1 according to week 9

# import tkinter as tk
# root = tk.Tk()
# root.title("Mouse drawing pad ")
# root.geometry("500x500")
# root.configure(background  = "white")
#
# brush_size= tk.IntVar(value= 5)
#
# top_frame= tk.Frame(root)
# top_frame.pack(fill="x" , padx = 10 , pady = 10)
#
# coordinates_label = tk.Label(top_frame , text= "Mouse coordinates " , font = ("segoe ui " , 12 ))
# coordinates_label.pack(side="left")
# tk.Label(top_frame, text = "brush size ").pack(side="left" , padx = 10)
# brush_spinbox= tk.Spinbox(top_frame , from_ = 1 , to = 20 , width = 5 , textvariable = brush_size )
# brush_spinbox.pack(side="left")
#
# canvas = tk.Canvas(root, bg = "white" , cursor = "cross" , highlightthickness = 1 , highlightbackground= "gray" )
# canvas.pack(fill= "both" , expand = True , padx = 10 , pady = 10)
#
# def draw(event):
#     size = brush_size.get()
#
#     x1 = event.x - size
#     y1 = event.y - size
#     x2 = event.x - size
#     y2 = event.y - size
#
#     canvas.create_oval(x1 , y1 , x2 , y2 , fill="black" , outline= "black")
#
# def show_coordinates(event):
#     coordinates_label.config(text = f"Mouse coordinates: x = {event.x} , y = {event.y} ")
#
# def clear_canvas():
#     canvas.delete("all")
#
#     canvas.bind("<B1-Motion>", draw)
#     canvas.bind("<Motion>", show_coordinates)
#
#     clear_button = tk.Button(top_frame, text= "clear" , command = clear_canvas , bg = "red" , fg = "white")
#     clear_button.pack(side="right" , padx = 10)
#
# def erase(event):
#     radius = 15
#     items = canvas.find_overlapping(
#         event.x - radius,
#         event.y - radius ,
#         event.x + radius ,
#         event.y + radius
#     )
#     for item in items:
#         canvas.delete(item)
#
#         canvas.bind("<Button-3" , erase)
#
# root.mainloop()

# practical lab 2 : keyboard controlled player

#
# import tkinter as tk
#
# root = tk.Tk()
# root.title("Lab 2 - Keyboard Controlled Player")
# root.geometry("700x500")
#
# # Player settings
# player_size = 40
# normal_speed = 10
# shift_speed = 25
#
# # Coordinates label
# position_label = tk.Label(
#     root,
#     text="X: 0, Y: 0",
#     font=("Arial", 12)
# )
# position_label.pack(pady=5)
#
# # Canvas
# canvas = tk.Canvas(
#     root,
#     width=650,
#     height=400,
#     bg="white"
# )
# canvas.pack(padx=10, pady=10)
#
# # Create player
# start_x = 305
# start_y = 180
#
# player = canvas.create_rectangle(
#     start_x, start_y,
#     start_x + player_size,
#     start_y + player_size,
#     fill="blue"
# )
#
# # Track Shift key
# shift_pressed = False
#
#
# def update_position():
#     x1, y1, x2, y2 = canvas.coords(player)
#     position_label.config(
#         text=f"X: {int(x1)}, Y: {int(y1)}"
#     )
#
#
# def move_player(event):
#     global shift_pressed
#
#     speed = shift_speed if shift_pressed else normal_speed
#
#     x1, y1, x2, y2 = canvas.coords(player)
#
#     if event.keysym == "Up":
#         dy = -speed
#         dx = 0
#     elif event.keysym == "Down":
#         dy = speed
#         dx = 0
#     elif event.keysym == "Left":
#         dx = -speed
#         dy = 0
#     elif event.keysym == "Right":
#         dx = speed
#         dy = 0
#     else:
#         return
#
#     # Keep player inside Canvas
#     dx = max(-x1, min(dx, canvas.winfo_width() - x2))
#     dy = max(-y1, min(dy, canvas.winfo_height() - y2))
#
#     canvas.move(player, dx, dy)
#     update_position()
#
#
# def shift_down(event):
#     global shift_pressed
#     shift_pressed = True
#
#
# def shift_up(event):
#     global shift_pressed
#     shift_pressed = False
#
#
# def reset_player(event=None):
#     canvas.coords(
#         player,
#         start_x, start_y,
#         start_x + player_size,
#         start_y + player_size
#     )
#     update_position()
#
#
# # Keyboard bindings
# root.bind("<Up>", move_player)
# root.bind("<Down>", move_player)
# root.bind("<Left>", move_player)
# root.bind("<Right>", move_player)
#
# root.bind("<Shift_L>", shift_down)
# root.bind("<Shift_R>", shift_down)
# root.bind("<KeyRelease-Shift_L>", shift_up)
# root.bind("<KeyRelease-Shift_R>", shift_up)
#
# root.bind("<r>", reset_player)
# root.bind("<R>", reset_player)
#
# # Give keyboard focus to the main window
# root.focus_set()
#
# update_position()
# root.mainloop()

# practical lab 3 : Bouncing Ball


# import tkinter as tk
#
# root = tk.Tk()
# root.title("Lab 3 - Bouncing Ball")
# root.geometry("700x500")
#
# # Canvas dimensions
# canvas_width = 650
# canvas_height = 380
# ball_radius = 20
#
# # Ball velocity
# dx = 4
# dy = 3
#
# # Animation state
# running = False
# animation_id = None
#
# # Speed control
# speed = 1
#
# # Canvas
# canvas = tk.Canvas(
#     root,
#     width=canvas_width,
#     height=canvas_height,
#     bg="white"
# )
# canvas.pack(padx=10, pady=10)
#
# # Create ball
# ball = canvas.create_oval(
#     100, 100,
#     100 + ball_radius * 2,
#     100 + ball_radius * 2,
#     fill="red",
#     outline="black"
# )
#
# # Status label
# status_label = tk.Label(
#     root,
#     text="Status: Paused",
#     font=("Arial", 11)
# )
# status_label.pack()
#
#
# def animate():
#     global dx, dy, animation_id
#
#     if not running:
#         return
#
#     # Current ball position
#     x1, y1, x2, y2 = canvas.coords(ball)
#
#     # Move ball
#     canvas.move(ball, dx * speed, dy * speed)
#
#     # New position
#     x1, y1, x2, y2 = canvas.coords(ball)
#
#     # Bounce from left and right
#     if x1 <= 0:
#         canvas.move(ball, -x1, 0)
#         dx = abs(dx)
#
#     elif x2 >= canvas_width:
#         canvas.move(ball, canvas_width - x2, 0)
#         dx = -abs(dx)
#
#     # Bounce from top and bottom
#     if y1 <= 0:
#         canvas.move(ball, 0, -y1)
#         dy = abs(dy)
#
#     elif y2 >= canvas_height:
#         canvas.move(ball, 0, canvas_height - y2)
#         dy = -abs(dy)
#
#     # Schedule next animation frame
#     animation_id = root.after(20, animate)
#
#
# def start_animation():
#     global running
#
#     if not running:
#         running = True
#         status_label.config(text="Status: Running")
#         animate()
#
#
# def pause_animation():
#     global running, animation_id
#
#     running = False
#
#     if animation_id is not None:
#         root.after_cancel(animation_id)
#         animation_id = None
#
#     status_label.config(text="Status: Paused")
#
#
# def reset_ball():
#     global dx, dy, speed
#
#     pause_animation()
#
#     canvas.coords(
#         ball,
#         100, 100,
#         100 + ball_radius * 2,
#         100 + ball_radius * 2
#     )
#
#     dx = 4
#     dy = 3
#     speed = 1
#
#     status_label.config(text="Status: Reset")
#
#
# def faster():
#     global speed
#     speed = min(speed + 0.5, 5)
#     status_label.config(text=f"Speed: {speed}x")
#
#
# def slower():
#     global speed
#     speed = max(speed - 0.5, 0.5)
#     status_label.config(text=f"Speed: {speed}x")
#
#
# # Control buttons
# button_frame = tk.Frame(root)
# button_frame.pack(pady=10)
#
# tk.Button(
#     button_frame,
#     text="Start",
#     width=10,
#     command=start_animation
# ).pack(side="left", padx=4)
#
# tk.Button(
#     button_frame,
#     text="Pause",
#     width=10,
#     command=pause_animation
# ).pack(side="left", padx=4)
#
# tk.Button(
#     button_frame,
#     text="Reset",
#     width=10,
#     command=reset_ball
# ).pack(side="left", padx=4)
#
# tk.Button(
#     button_frame,
#     text="Faster",
#     width=10,
#     command=faster
# ).pack(side="left", padx=4)
#
# tk.Button(
#     button_frame,
#     text="Slower",
#     width=10,
#     command=slower
# ).pack(side="left", padx=4)
#
# root.mainloop()

