
# # practical lab 1

# import tkinter as tk
#  root = tk.Tk()

# root.title(" practice event handler ")
# root.geometry("500x500")
# root.configure(bg="light blue")
#
# button_click = tk.Button(root , text = "Click me")
# button_click.grid(row = 0, column = 0)
#
#
# def on_click(event):
#     print("Clicked")
#     print("x = " , event.x)
#     print("y = " , event.y)
#
# root.bind(
#     "<Button-1>",
#     on_click
# )
#
# textbox_large = tk.Text(root)
# textbox_large.grid(row = 1, column = 1)
#
# root.mainloop()


# practical lab 2 : keyboard event viewer

# import tkinter as tk
#
# root = tk.Tk()
# root.title("Keyboard Events")
# root.geometry("500x300")
# root.configure(background="lightblue")
#
#
# # Function for any key pressed
# def show_key(event):
#     label.config(
#         text="Key: " + event.keysym +
#              "   Character: " + event.char
#     )
#
#
# # Function for Escape
# def clear_label(event):
#     label.config(text="Cleared")
#
#
# # Function for Ctrl + S
# def save_message(event):
#     label.config(text="Saved successfully!")
#
#
# # Function for Entry
# def entry_key(event):
#     entry_label.config(
#         text="Entry Key: " + event.keysym
#     )
#
#
# # Main Label
# label = tk.Label(
#     root,
#     text="Press any key",
#     font=("Arial", 16)
# )
# label.pack(pady=20)
#
#
# # Entry
# entry = tk.Entry(
#     root,
#     width=30,
#     font=("Arial", 14)
# )
# entry.pack(pady=10)
#
#
# # Entry event label
# entry_label = tk.Label(
#     root,
#     text="Entry event...",
#     font=("Arial", 12)
# )
# entry_label.pack(pady=10)
#
#
# # Root window events
# root.bind("<KeyPress>", show_key)
# root.bind("<Escape>", clear_label)
# root.bind("<Control-s>", save_message)
#
# # Entry keyboard event
# entry.bind("<KeyPress>", entry_key)
#
#
# root.mainloop()


# practical lab 3 : Event _ Drive login form

# import tkinter as tk
#
# def clear_form():
#     username_entry.delete(0, tk.END)
#     password_entry.delete(0, tk.END)
#     status_label.config(text="")
#     username_entry.focus()
#
#
# def validate_login():
#     username = username_entry.get().strip()
#     password = password_entry.get()
#
#     if username == "":
#         status_label.config(text="Please enter username")
#         username_entry.focus()
#
#     elif password == "":
#         status_label.config(text="Please enter password")
#         password_entry.focus()
#
#     elif username == "admin" and password == "1234":
#         status_label.config(text="Login successful!")
#
#     else:
#         status_label.config(text="Invalid username or password")
#
#
# def login(event=None):
#     validate_login()
#
#
# def focus_in(event):
#
#     event.widget.config(bg="lightyellow")
#
#
# def focus_out(event):
#     event.widget.config(bg="white")
#
# root = tk.Tk()
# root.title("Event-Driven Login Form")
# root.geometry("500x500")
# root.configure(background="lightblue")
# root.resizable(False, False)
#
# title_label = tk.Label(
#     root,
#     text="Login Form",
#     font=("Arial", 20, "bold")
# )
#
# title_label.pack(pady=20)
#
# username_label = tk.Label(
#     root,
#     text="Username:",
#     font=("Arial", 12)
# )
#
# username_label.pack()
#
# username_entry = tk.Entry(
#     root,
#     font=("Arial", 12),
#     width=30
# )
#
# username_entry.pack(pady=5)
#
# password_label = tk.Label(
#     root,
#     text="Password:",
#     font=("Arial", 12)
# )
#
# password_label.pack(pady=(10, 0))
#
# password_entry = tk.Entry(
#     root,
#     font=("Arial", 12),
#     width=30,
#     show="*"
# )
#
# password_entry.pack(pady=5)
#
# login_button = tk.Button(
#     root,
#     text="Login",
#     font=("Arial", 12, "bold"),
#     width=15,
#     command=login
# )
#
# login_button.pack(pady=15)
#
#
# status_label = tk.Label(
#     root,
#     text="",
#     font=("Arial", 11)
# )
#
# status_label.pack(pady=5)
#
# username_entry.bind("<FocusIn>", focus_in)
# username_entry.bind("<FocusOut>", focus_out)
#
# password_entry.bind("<FocusIn>", focus_in)
# password_entry.bind("<FocusOut>", focus_out)
#
# root.bind("<Return>", login)
#
# root.bind("<Escape>", lambda event: clear_form())
#
# username_entry.focus()
#
# root.mainloop()



