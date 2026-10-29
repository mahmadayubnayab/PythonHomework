# practice of Gui programing

# import tkinter as tk
# from datetime import datetime
# root = tk.Tk()
#
# root.geometry('600x600')
# root.configure(background = "white")
# root.grid_rowconfigure(1, weight = 1)
# root.grid_columnconfigure(1, weight = 1)
#
# header  = tk.Label(root , text = "course management system " , font = ("Segoe UI", 30 , 'bold') , bg = "light blue" , fg = "black" )
# header.grid(row = 0, column = 0 , columnspan = 4, sticky = "ew")
# header.grid_rowconfigure(0, weight = 1)
#
# datetime_label = tk.Label(header, text = "" , font = ("segoe ui" ,15, 'bold' ) , bg = "light blue" , fg = "black")
# datetime_label.grid(row = 0, column = 0)
#
# def update_datetime():
#     Current_time = datetime.now().strftime(f"%y-%m-%d {'&'} %H:%M:%S")
#
#     datetime_label.configure( text = Current_time)
#     datetime_label.grid(row = 0 , column = 0 , pady = 1 , padx = 1000 )
#     root.after(1000, update_datetime)
#     update_datetime()
#
# root.mainloop()

# practical lab1 : Profile form

#
# import tkinter as tk
# from tkinter import messagebox
#
# root = tk.Tk()
# root.title("Practical Lab 1 - Profile Form")
# root.geometry("600x550")
# root.configure(bg="#EAF0F6")
#
# # Header Frame
# header_frame = tk.Frame(root, bg="#1F3A5F")
# header_frame.pack(fill="x")
#
# title = tk.Label(
#     header_frame,
#     text="Student Profile Form",
#     font=("Arial", 20, "bold"),
#     bg="#1F3A5F",
#     fg="white",
#     pady=15
# )
# title.pack()
#
# # Form Frame
# form_frame = tk.Frame(root, bg="white", padx=25, pady=20)
# form_frame.pack(fill="both", expand=True, padx=20, pady=15)
#
# # Form fields
# fields = [
#     "Full Name",
#     "Student ID",
#     "Email",
#     "Phone"
# ]
#
# entries = {}
#
# for row, field in enumerate(fields):
#     label = tk.Label(
#         form_frame,
#         text=field + ":",
#         font=("Arial", 11),
#         bg="white"
#     )
#     label.grid(row=row, column=0, sticky="w", pady=8)
#
#     entry = tk.Entry(form_frame, font=("Arial", 11), width=35)
#     entry.grid(row=row, column=1, sticky="ew", pady=8)
#
#     entries[field] = entry
#
# # Address
# address_label = tk.Label(
#     form_frame,
#     text="Address:",
#     font=("Arial", 11),
#     bg="white"
# )
# address_label.grid(row=4, column=0, sticky="nw", pady=8)
#
# address_text = tk.Text(form_frame, width=35, height=4, font=("Arial", 11))
# address_text.grid(row=4, column=1, sticky="ew", pady=8)
#
# form_frame.columnconfigure(1, weight=1)
#
# # Status message
# status_label = tk.Label(
#     root,
#     text="Ready",
#     font=("Arial", 10),
#     bg="#EAF0F6",
#     fg="#1F3A5F"
# )
# status_label.pack(pady=5)
#
# # Save function
# def save_data():
#     name = entries["Full Name"].get().strip()
#     student_id = entries["Student ID"].get().strip()
#
#     if not name or not student_id:
#         messagebox.showwarning(
#             "Missing Information",
#             "Please enter Full Name and Student ID."
#         )
#         return
#
#     status_label.config(
#         text=f"Profile saved for {name}",
#         fg="green"
#     )
#
#     messagebox.showinfo(
#         "Success",
#         "Profile information saved successfully!"
#     )
#
# # Clear function
# def clear_form():
#     for entry in entries.values():
#         entry.delete(0, tk.END)
#
#     address_text.delete("1.0", tk.END)
#     status_label.config(text="Form cleared", fg="#1F3A5F")
#
# # Action Frame
# action_frame = tk.Frame(root, bg="#EAF0F6")
# action_frame.pack(pady=10)
#
# tk.Button(
#     action_frame,
#     text="Save",
#     command=save_data,
#     bg="#218838",
#     fg="white",
#     width=12,
#     font=("Arial", 11, "bold")
# ).grid(row=0, column=0, padx=10)
#
# tk.Button(
#     action_frame,
#     text="Clear",
#     command=clear_form,
#     bg="#C0392B",
#     fg="white",
#     width=12,
#     font=("Arial", 11, "bold")
# ).grid(row=0, column=1, padx=10)
#
# root.mainloop()

# practical lab 2 : Notes Editor

#
# import tkinter as tk
#
# root = tk.Tk()
# root.title("Practical Lab 2 - Notes Editor")
# root.geometry("750x500")
# root.configure(bg="#EAF0F6")
#
# # Header Frame
# header_frame = tk.Frame(root, bg="#1F3A5F")
# header_frame.pack(fill="x")
#
# title = tk.Label(
#     header_frame,
#     text="My Notes Editor",
#     font=("Arial", 19, "bold"),
#     bg="#1F3A5F",
#     fg="white",
#     pady=12
# )
# title.pack()
#
# # Main text editor
# text_frame = tk.Frame(root, bg="white")
# text_frame.pack(fill="both", expand=True, padx=15, pady=15)
#
# notes_text = tk.Text(
#     text_frame,
#     font=("Arial", 12),
#     wrap="word",
#     undo=True
# )
# notes_text.pack(fill="both", expand=True, padx=5, pady=5)
#
# # Status label
# status_label = tk.Label(
#     root,
#     text="Status: Ready",
#     anchor="w",
#     bg="#EAF0F6",
#     fg="#1F3A5F",
#     font=("Arial", 10)
# )
# status_label.pack(fill="x", padx=15)
#
# # Functions
# def clear_text():
#     notes_text.config(state="normal")
#     notes_text.delete("1.0", tk.END)
#     status_label.config(text="Status: Text cleared")
#
# def insert_sample():
#     notes_text.config(state="normal")
#     notes_text.delete("1.0", tk.END)
#     notes_text.insert(
#         "1.0",
#         "My Study Notes\n\n"
#         "1. Learn Python.\n"
#         "2. Practice Tkinter.\n"
#         "3. Build small projects.\n"
#     )
#     status_label.config(text="Status: Sample text inserted")
#
# def disable_text():
#     notes_text.config(state="disabled")
#     status_label.config(text="Status: Editing disabled")
#
# def enable_text():
#     notes_text.config(state="normal")
#     status_label.config(text="Status: Editing enabled")
#
# # Action Frame
# action_frame = tk.Frame(root, bg="#EAF0F6")
# action_frame.pack(fill="x", padx=10, pady=10)
#
# tk.Button(
#     action_frame, text="Clear",
#     command=clear_text
# ).pack(side="left", padx=5)
#
# tk.Button(
#     action_frame, text="Insert Sample Text",
#     command=insert_sample
# ).pack(side="left", padx=5)
#
# tk.Button(
#     action_frame, text="Disable",
#     command=disable_text
# ).pack(side="left", padx=5)
#
# tk.Button(
#     action_frame, text="Enable",
#     command=enable_text
# ).pack(side="left", padx=5)
#
# root.mainloop()

