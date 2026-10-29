# # practical lab 1 : setting panel
#
#
# import tkinter as tk
# from tkinter import ttk, messagebox
#
# root = tk.Tk()
# root.title("Lab 1 - Settings Panel")
# root.geometry("520x620")
#
# # Variables
# email_var = tk.BooleanVar(value=True)
# sms_var = tk.BooleanVar(value=False)
# desktop_var = tk.BooleanVar(value=True)
# theme_var = tk.StringVar(value="Light")
# volume_var = tk.IntVar(value=50)
# language_var = tk.StringVar(value="English")
#
# # Notification settings
# notify_frame = ttk.LabelFrame(root, text="Notifications", padding=10)
# notify_frame.pack(fill="x", padx=15, pady=8)
#
# ttk.Checkbutton(
#     notify_frame, text="Email Notifications",
#     variable=email_var
# ).pack(anchor="w")
#
# ttk.Checkbutton(
#     notify_frame, text="SMS Notifications",
#     variable=sms_var
# ).pack(anchor="w")
#
# ttk.Checkbutton(
#     notify_frame, text="Desktop Notifications",
#     variable=desktop_var
# ).pack(anchor="w")
#
# # Theme settings
# theme_frame = ttk.LabelFrame(root, text="Theme", padding=10)
# theme_frame.pack(fill="x", padx=15, pady=8)
#
# for theme in ["Light", "Dark", "System"]:
#     ttk.Radiobutton(
#         theme_frame, text=theme,
#         variable=theme_var, value=theme
#     ).pack(side="left", padx=10)
#
# # Volume
# volume_frame = ttk.LabelFrame(
#     root, text="Notification Volume", padding=10
# )
# volume_frame.pack(fill="x", padx=15, pady=8)
#
# tk.Scale(
#     volume_frame, from_=0, to=100,
#     orient="horizontal",
#     variable=volume_var,
#     label="Volume (%)"
# ).pack(fill="x")
#
# # Language
# language_frame = ttk.LabelFrame(
#     root, text="Language", padding=10
# )
# language_frame.pack(fill="x", padx=15, pady=8)
#
# language_box = ttk.Combobox(
#     language_frame,
#     textvariable=language_var,
#     values=["English", "Pashto", "Dari"],
#     state="readonly"
# )
# language_box.pack(fill="x")
#
# # Summary
# summary = tk.Label(
#     root, text="Selected settings will appear here.",
#     justify="left", anchor="w",
#     wraplength=470, bg="white",
#     relief="groove", padx=10, pady=10
# )
# summary.pack(fill="x", padx=15, pady=10)
#
#
# def save_settings():
#     text = (
#         f"Email: {'On' if email_var.get() else 'Off'}\n"
#         f"SMS: {'On' if sms_var.get() else 'Off'}\n"
#         f"Desktop: {'On' if desktop_var.get() else 'Off'}\n"
#         f"Theme: {theme_var.get()}\n"
#         f"Volume: {volume_var.get()}%\n"
#         f"Language: {language_var.get()}"
#     )
#     summary.config(text=text)
#     messagebox.showinfo("Saved", "Settings saved successfully!")
#
#
# def reset_settings():
#     email_var.set(True)
#     sms_var.set(False)
#     desktop_var.set(True)
#     theme_var.set("Light")
#     volume_var.set(50)
#     language_var.set("English")
#     summary.config(text="Settings have been reset.")
#
#
# button_frame = ttk.Frame(root)
# button_frame.pack(pady=5)
#
# ttk.Button(
#     button_frame, text="Save",
#     command=save_settings
# ).pack(side="left", padx=10)
#
# ttk.Button(
#     button_frame, text="Reset",
#     command=reset_settings
# ).pack(side="left", padx=10)
#
# root.mainloop()

# practical lab 2 : course selection


# import tkinter as tk
# from tkinter import ttk
#
# root = tk.Tk()
# root.title("Lab 2 - Course Selection")
# root.geometry("550x580")
#
# courses = [
#     "Programming Fundamentals",
#     "Object Oriented Programming",
#     "Database Systems",
#     "Python Programming",
#     "Web Development",
#     "Computer Networks",
#     "Operating Systems",
#     "Data Structures",
#     "Algorithms",
#     "Information Systems",
#     "Software Engineering",
#     "Computer Architecture",
#     "Discrete Mathematics",
#     "Cyber Security",
#     "Artificial Intelligence"
# ]
#
# # Title
# tk.Label(
#     root, text="Course Selection",
#     font=("Arial", 18, "bold")
# ).pack(pady=10)
#
# # Course frame
# course_frame = ttk.LabelFrame(
#     root, text="Select Multiple Courses", padding=10
# )
# course_frame.pack(fill="both", expand=True, padx=15, pady=5)
#
# # Listbox with multiple selection
# list_frame = ttk.Frame(course_frame)
# list_frame.pack(fill="both", expand=True)
#
# scrollbar = ttk.Scrollbar(
#     list_frame, orient="vertical"
# )
# scrollbar.pack(side="right", fill="y")
#
# course_list = tk.Listbox(
#     list_frame,
#     selectmode=tk.EXTENDED,
#     height=12,
#     yscrollcommand=scrollbar.set,
#     exportselection=False
# )
# course_list.pack(side="left", fill="both", expand=True)
#
# scrollbar.config(command=course_list.yview)
#
# for course in courses:
#     course_list.insert(tk.END, course)
#
# # Semester selection
# semester_frame = ttk.Frame(root)
# semester_frame.pack(fill="x", padx=15, pady=10)
#
# ttk.Label(
#     semester_frame, text="Select Semester:"
# ).pack(side="left", padx=5)
#
# semester_var = tk.StringVar(value="Semester 1")
#
# semester_box = ttk.Combobox(
#     semester_frame,
#     textvariable=semester_var,
#     values=[
#         "Semester 1", "Semester 2",
#         "Semester 3", "Semester 4",
#         "Semester 5", "Semester 6",
#         "Semester 7", "Semester 8"
#     ],
#     state="readonly",
#     width=18
# )
# semester_box.pack(side="left", padx=5)
#
# # Count selected courses
# count_label = ttk.Label(
#     root, text="Selected courses: 0"
# )
# count_label.pack(pady=5)
#
# # Result area
# result = tk.Text(
#     root, height=7, width=55,
#     wrap="word", state="disabled"
# )
# result.pack(padx=15, pady=5, fill="x")
#
#
# def update_count(event=None):
#     selected = course_list.curselection()
#     count_label.config(
#         text=f"Selected courses: {len(selected)}"
#     )
#
#
# def show_selection():
#     selected_indices = course_list.curselection()
#     selected_courses = [
#         course_list.get(i) for i in selected_indices
#     ]
#
#     result.config(state="normal")
#     result.delete("1.0", tk.END)
#
#     result.insert(
#         tk.END,
#         f"Semester: {semester_var.get()}\n"
#     )
#     result.insert(
#         tk.END,
#         f"Number of courses: {len(selected_courses)}\n\n"
#     )
#
#     if selected_courses:
#         result.insert(
#             tk.END,
#             "\n".join(selected_courses)
#         )
#     else:
#         result.insert(tk.END, "No courses selected.")
#
#     result.config(state="disabled")
#
#
# def clear_selection():
#     course_list.selection_clear(0, tk.END)
#     update_count()
#
#     result.config(state="normal")
#     result.delete("1.0", tk.END)
#     result.config(state="disabled")
#
#
# # Handle ListboxSelect event
# course_list.bind("<<ListboxSelect>>", update_count)
#
# # Buttons
# button_frame = ttk.Frame(root)
# button_frame.pack(pady=10)
#
# ttk.Button(
#     button_frame,
#     text="Show Selection",
#     command=show_selection
# ).pack(side="left", padx=5)
#
# ttk.Button(
#     button_frame,
#     text="Clear Selection",
#     command=clear_selection
# ).pack(side="left", padx=5)
#
# root.mainloop()

# practical lab 3 : Students preferences form


# import tkinter as tk
# from tkinter import ttk, messagebox
#
# root = tk.Tk()
# root.title("Lab 3 - Student Preferences Form")
# root.geometry("620x780")
#
# # Variables
# name_var = tk.StringVar()
# department_var = tk.StringVar(value="Information Systems")
# study_var = tk.StringVar(value="Full-time")
#
# email_var = tk.BooleanVar(value=True)
# sms_var = tk.BooleanVar(value=False)
# phone_var = tk.BooleanVar(value=True)
#
# experience_var = tk.IntVar(value=1)
#
# skills = [
#     "Python",
#     "Java",
#     "SQL",
#     "HTML/CSS",
#     "Networking",
#     "Tkinter",
#     "Database Design",
#     "Problem Solving"
# ]
#
# # Student name
# name_frame = ttk.LabelFrame(
#     root, text="Student Information", padding=10
# )
# name_frame.pack(fill="x", padx=15, pady=8)
#
# ttk.Label(
#     name_frame, text="Student Name:"
# ).pack(anchor="w")
#
# name_entry = ttk.Entry(
#     name_frame, textvariable=name_var
# )
# name_entry.pack(fill="x", pady=5)
#
# ttk.Label(
#     name_frame, text="Department:"
# ).pack(anchor="w", pady=(5, 0))
#
# department_box = ttk.Combobox(
#     name_frame,
#     textvariable=department_var,
#     values=[
#         "Computer Science",
#         "Information Systems",
#         "Information Technology",
#         "Software Engineering"
#     ],
#     state="readonly"
# )
# department_box.pack(fill="x", pady=5)
#
# # Study mode
# study_frame = ttk.LabelFrame(
#     root, text="Study Mode", padding=10
# )
# study_frame.pack(fill="x", padx=15, pady=8)
#
# for mode in ["Full-time", "Part-time", "Online"]:
#     ttk.Radiobutton(
#         study_frame,
#         text=mode,
#         variable=study_var,
#         value=mode
#     ).pack(side="left", padx=10)
#
# # Communication preferences
# communication_frame = ttk.LabelFrame(
#     root, text="Communication Preferences", padding=10
# )
# communication_frame.pack(fill="x", padx=15, pady=8)
#
# ttk.Checkbutton(
#     communication_frame,
#     text="Email",
#     variable=email_var
# ).pack(side="left", padx=10)
#
# ttk.Checkbutton(
#     communication_frame,
#     text="SMS",
#     variable=sms_var
# ).pack(side="left", padx=10)
#
# ttk.Checkbutton(
#     communication_frame,
#     text="Phone",
#     variable=phone_var
# ).pack(side="left", padx=10)
#
# # Programming experience
# experience_frame = ttk.LabelFrame(
#     root, text="Programming Experience", padding=10
# )
# experience_frame.pack(fill="x", padx=15, pady=8)
#
# experience_scale = tk.Scale(
#     experience_frame,
#     from_=0,
#     to=10,
#     orient="horizontal",
#     variable=experience_var,
#     label="Experience Level (0 = Beginner, 10 = Advanced)"
# )
# experience_scale.pack(fill="x")
#
# # Skills selection
# skills_frame = ttk.LabelFrame(
#     root, text="Select Multiple Skills", padding=10
# )
# skills_frame.pack(fill="both", expand=True, padx=15, pady=8)
#
# skills_list = tk.Listbox(
#     skills_frame,
#     selectmode=tk.EXTENDED,
#     height=5,
#     exportselection=False
# )
# skills_list.pack(fill="both", expand=True)
#
# for skill in skills:
#     skills_list.insert(tk.END, skill)
#
# # Summary area
# summary = tk.Text(
#     root, height=9, width=65,
#     wrap="word", state="disabled"
# )
# summary.pack(fill="x", padx=15, pady=8)
#
#
# def submit_form():
#     name = name_var.get().strip()
#
#     # Validation
#     if not name:
#         messagebox.showerror(
#             "Validation Error",
#             "Please enter the student name."
#         )
#         name_entry.focus_set()
#         return
#
#     selected_skills = [
#         skills_list.get(i)
#         for i in skills_list.curselection()
#     ]
#
#     communication = []
#
#     if email_var.get():
#         communication.append("Email")
#     if sms_var.get():
#         communication.append("SMS")
#     if phone_var.get():
#         communication.append("Phone")
#
#     if not communication:
#         communication_text = "None"
#     else:
#         communication_text = ", ".join(communication)
#
#     if not selected_skills:
#         skills_text = "None"
#     else:
#         skills_text = ", ".join(selected_skills)
#
#     # Build structured summary
#     text = (
#         f"STUDENT PREFERENCES SUMMARY\n"
#         f"{'=' * 32}\n"
#         f"Name: {name}\n"
#         f"Department: {department_var.get()}\n"
#         f"Study Mode: {study_var.get()}\n"
#         f"Communication: {communication_text}\n"
#         f"Programming Experience: {experience_var.get()}/10\n"
#         f"Selected Skills: {skills_text}"
#     )
#
#     summary.config(state="normal")
#     summary.delete("1.0", tk.END)
#     summary.insert("1.0", text)
#     summary.config(state="disabled")
#
#
# def reset_form():
#     name_var.set("")
#     department_var.set("Information Systems")
#     study_var.set("Full-time")
#
#     email_var.set(True)
#     sms_var.set(False)
#     phone_var.set(True)
#
#     experience_var.set(1)
#     skills_list.selection_clear(0, tk.END)
#
#     summary.config(state="normal")
#     summary.delete("1.0", tk.END)
#     summary.config(state="disabled")
#
#
# # Buttons
# button_frame = ttk.Frame(root)
# button_frame.pack(pady=10)
#
# ttk.Button(
#     button_frame,
#     text="Submit",
#     command=submit_form
# ).pack(side="left", padx=10)
#
# ttk.Button(
#     button_frame,
#     text="Reset",
#     command=reset_form
# ).pack(side="left", padx=10)
#
# root.mainloop()

