import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title(" School Management System ")
root.geometry("600x600")
root.configure(background="white")


root.grid_columnconfigure(1, weight=1)
root.grid_rowconfigure(1, weight=1)

header = tk.Label(root , text = " School Management System " , font =("Segoe UI", 30 ,"bold") , bg = "#1F4E78" , fg = "white" )
header.grid(row= 0 , column =0 , columnspan = 4 , sticky = "ew", pady = 0)
header.grid_rowconfigure(0, weight=1)

side_bar = tk.Frame(root , bg = "#1F4E78")
side_bar.grid(row = 1,column = 0  , sticky = "nsew")
side_bar.grid_columnconfigure(0 , weight=1)
side_bar.grid_rowconfigure(6, weight=1)


content_Frame = tk.Frame(root)
content_Frame.grid(row = 1 , column = 1 , sticky = "nsew")
content_Frame.rowconfigure(0, weight=1)
content_Frame.columnconfigure(0, weight=1)


Students_button = tk.Button(side_bar , text = "Students" , font= ('segoe Ui ' , 15 ,'bold') , bg = "#1F4E78" , fg = "white",  command = lambda: show_form_student())
Students_button.grid(row = 1 , column = 0 , padx= 10 , pady = 3 )

Teachers_button= tk.Button(side_bar , text = "Teachers" , font= ('segoe ui ' , 15  , 'bold') ,  bg = "#1F4E78" , fg = "white",command = lambda: show_form_teacher())
Teachers_button.grid(row = 2 , column = 0 , padx = 10 , pady = 3  )

Fees_button = tk.Button(side_bar, text = "Fees       " , font = (' segoe ui ' , 15 , 'bold' ) ,  bg = "#1F4E78" , fg = "white", command = lambda: show_form_fees())
Fees_button.grid(row= 3 , column = 0 , padx= 10 , pady = 3 )

Classes_button= tk.Button(side_bar, text = "Classes  " , font = ('segoe', 15, 'bold'), bg = "#1F4E78" , fg = "white",  command = lambda: show_form_classes())
Classes_button.grid(row = 4 , column = 0 , padx= 10 , pady = 3 )

Setting_button = tk.Button(side_bar , text = "Setting   " , font = ('segoe ui ', 15 , 'bold'),  bg = "#1F4E78" , fg = "white", command = lambda : setting_login())
Setting_button.grid(row= 5 , column = 0 , padx = 10 , pady = 3 )

close_button = tk.Button (side_bar , text = "   Close   " ,font = ("segoe ui " , 15 , "bold"), bg = "red" , fg = "white" , command =  lambda : close_window() )
close_button.grid(row = 7 , column = 0 , pady = 10)

# close button
def close_window():
    answer = messagebox.askyesno(" Confirm Close ", " Are you sure you want to close? ")
    if answer:
        root.destroy()

# check login
def check_longin(login_window , username_entry , password_entry ):
    username = username_entry.get()
    password = password_entry.get()

    correct_username = "admin"
    correct_password = "1234"

    if username == correct_username and password == correct_password:
     login_window.destroy()
     show_form_setting()
    else:
        messagebox.showerror(" Access designed ", " wrong username or password ")

# setting limit

def setting_login():
    login_window = tk.Toplevel(root)

    login_window.title("Setting permission ")
    login_window.geometry("400x400")
    login_window.resizable(False, False)

    tk.Label(login_window , text = "Setting access" ,font = ("segoe ui " , 15 , 'bold') ).grid(row = 1 , column = 0  )

    tk.Label(login_window , text = "username : ",font = ("segoe ui " , 12, 'bold') ).grid(row = 2 , column = 0 , sticky = "ew")
    username_entry = tk.Entry(login_window)
    username_entry.grid(row = 2 , column = 1)

    tk.Label(login_window , text = "password : ",font = ("segoe ui " , 12 , 'bold') ).grid(row = 3 , column = 0 , sticky = "ew")
    password_entry = tk.Entry(login_window , show = "*")
    password_entry.grid(row = 3 , column = 1)

    login_button = tk.Button(login_window , text = "   OK   ",font = ("segoe ui " , 12 , 'bold') , bg = "lightblue"  , command = lambda : check_longin(login_window , username_entry , password_entry ))
    login_button.grid(row = 4 , column = 0  , pady = 10)

    username_entry.focus()


def show_form_student():

    student_form = tk.Frame(content_Frame , bg = "white")
    student_form.grid(row = 0 , column = 0 , sticky= "nsew" )
    student_form.rowconfigure(1, weight=1)
    student_form.columnconfigure(0, weight=1)


    student_header= tk.Frame(student_form , bg = "lightblue")
    student_header.grid(row = 0 , column = 0 , sticky = "ew")
    student_header.columnconfigure(0, weight=1)


    form_frame = tk.Frame(student_form , bg = "white")
    form_frame.grid(row = 1 , column = 0 , sticky = "nw")

    tk.Label(student_header , text=" Student Registration  " , font = ('Segoe ui ' , 25 , 'bold') , bg = "lightblue").grid(row = 1 , column = 0 , sticky = "nw" )

    tk.Label(form_frame , text = "Student_id : " , font= ("segoe ui " , 12 , 'bold ')).grid(row = 1 , column = 0 ,sticky = "ew" ,  padx = 10,pady = 10)
    tk.Entry(form_frame).grid(row= 1 , column = 1 , padx = 20 , pady = 8)

    tk.Label(form_frame , text = "full_name :    ", font= ("segoe ui " , 12 , 'bold ')).grid(row = 2 , column = 0 , sticky = "ew", padx = 10,pady = 10)
    tk.Entry(form_frame).grid(row= 2 , column = 1 , padx = 10 , pady = 10)

    tk.Label(form_frame , text = "Father_name:", font= ("segoe ui " , 12 , 'bold ')).grid(row = 3 , column = 0 , sticky = "ew", padx = 10,pady = 10)
    tk.Entry(form_frame).grid(row= 3 , column = 1 , padx = 10 , pady = 10)

    tk.Label(form_frame, text = "G/Father_name:" , font= ("segoe ui" , 12 , "bold")).grid(row = 4 , column = 0 , sticky = "ew" , padx = 10 , pady = 10)
    tk.Entry(form_frame).grid(row = 4 , column = 1 , padx = 10 , pady = 10)

    tk.Label(form_frame , text = "Bioghraphy_number:" , font= ("segoe ui", 12 , "bold")).grid(row=5 , column=0 , sticky = "ew" , padx = 10 , pady = 10)
    tk.Entry(form_frame).grid(row=5 , column = 1 , padx = 10 , pady = 10)

    tk.Label(form_frame, text = "asas_number :" , font= ("segoe ui" , 12 , "bold")).grid(row = 6 , column = 0 ,  sticky = "ew",padx = 10 , pady = 10)
    tk.Entry(form_frame).grid(row = 6 , column = 1 , padx = 10 , pady = 10)

    tk.Label(form_frame, text = "phone_number:" , font = ("segoe ui", 12 , "bold")).grid(row = 7 , column=0 , sticky = "ew", padx = 10 , pady= 10)
    tk.Entry(form_frame).grid(row = 7 , column = 1 , padx = 10 , pady = 10)

    tk.Label(form_frame, text = "Class_name:" , font =("segoe ui" , 12 , "bold")).grid(row = 8 , column=0 , sticky = "ew", padx = 10 , pady = 10)
    tk.Entry(form_frame).grid(row = 8 , column = 1 , padx = 10 , pady = 10)

    tk.Label(form_frame , text = "Registration Date:", font= ("segoe ui", 12 , "bold")).grid(row = 9 , column = 0, sticky = "ew", padx = 10 , pady = 10)
    tk.Entry(form_frame).grid(row = 9 , column = 1 , padx = 10 , pady = 10)

    add_student_button = tk.Button(form_frame ,  text = " add Student " , font=("segoe " , 14 , "bold ") , bg = "lightblue"  ).grid(row = 10  , column = 1 , columnspan = 2 , padx = 10)


def show_form_teacher():



    teacher_form = tk.Frame(content_Frame , bg = "white")
    teacher_form.grid(row = 0 , column = 0 ,sticky = "nsew")
    teacher_form.rowconfigure(1, weight=1)
    teacher_form.columnconfigure(0, weight=1)

    teacher_header = tk.Frame(teacher_form , bg = "lightblue")
    teacher_header.grid(row = 0 , column = 0 , sticky = "ew")
    teacher_header.columnconfigure(0, weight=1)

    form_frame = tk.Frame(teacher_form, bg = "white")
    form_frame.grid(row = 1 , column = 0 , sticky = "nw")

    tk.Label(teacher_header , text=" Teacher Registration " , font = ('segoe ui' , 25 , 'bold') , bg = "lightblue").grid(row= 0 , column = 0 ,sticky="nw")

    tk.Label(form_frame,text = " Teacher_id :" , font=("segoe ui" , 12 , 'bold')).grid(row = 1 , column = 0 ,sticky = "ew", padx = 10,pady = 10)
    tk.Entry(form_frame).grid(row = 1 , column = 1 , padx = 10 , pady = 8)

    tk.Label(form_frame, text = "  full_name :", font=("segoe ui" , 12 , 'bold')).grid(row = 2 , column = 0,sticky = "ew" , padx = 10,pady = 10)
    tk.Entry(form_frame).grid(row = 2 , column = 1 , padx = 10 , pady = 10)

    tk.Label(form_frame, text = "  Department :", font=("segoe ui" , 12 , 'bold')).grid(row = 3 , column = 0 ,sticky = "ew" , padx = 10,pady = 10)
    tk.Entry(form_frame).grid(row = 3 , column = 1 , padx = 10 , pady = 10)

    tk.Label(form_frame , text = "  Subject :", font=("segoe ui" , 12 , 'bold') ).grid(row = 4 , column = 0 ,sticky = "ew" , padx = 10,pady = 10)
    tk.Entry(form_frame).grid(row = 4 , column = 1 , padx = 10 , pady = 10)

    tk.Label(form_frame, text = "salary : " , font = ("segoe ui", 12, "bold")).grid(row= 7 , column = 0,sticky = "ew" , padx = 10,pady = 10)
    tk.Entry(form_frame).grid(row = 7 , column = 1 , padx = 10 , pady = 10)

    tk.Label(form_frame, text = "Phone_number :", font=("segoe ui" , 12 , 'bold')).grid(row = 6 , column = 0 ,sticky = "ew", padx = 10,pady = 8)
    tk.Entry(form_frame).grid(row = 6 , column = 1 , padx = 10 , pady = 10)

    tk.Label(form_frame, text="Bioghraphy_number:", font=("segoe ui", 12, "bold")).grid(row=5, column=0, sticky="ew", padx = 10,pady = 10)
    tk.Entry(form_frame).grid(row=5 , column = 1 , padx = 10 , pady = 10)


    Add_Teacher_button = tk.Button(form_frame , text = "add Teacher" , font= ("segoe ui" , 12, "bold"), bg = "lightblue" ).grid(row = 8 , column = 1, columnspan = 2 , padx = 10  )


def show_form_fees():

    fees_form = tk.Frame(content_Frame , bg = "white")
    fees_form.grid(row = 0 , column = 0 ,sticky = "nsew")
    fees_form.rowconfigure(1, weight=1)
    fees_form.columnconfigure(0, weight=1)

    fees_header = tk.Frame(fees_form , bg = "lightblue")
    fees_header.grid(row = 0 , column = 0 , sticky = "ew")
    fees_header.columnconfigure(0, weight=1)


    form_frame = tk.Frame(fees_form , bg = "white" )
    form_frame.grid(row = 1 , column = 0 , sticky = "nw")

    tk.Label(fees_header, text = " Fees Registration " , font = ('segoe ui ' , 25 , 'bold ') , bg = "lightblue" ).grid(row = 0 , column = 0 ,sticky = "nw")

    tk.Label(form_frame , text = "Student_id : " , font=("segoe ui" , 12 , 'bold')).grid(row = 1 , column = 0 ,sticky= "ew",  padx = 10,pady = 10)
    tk.Entry(form_frame).grid(row = 1 , column = 1 , padx = 10 , pady = 10)

    tk.Label(form_frame , text = "Teacher_name : ", font=("segoe ui" , 12 , 'bold')).grid(row = 2 , column = 0 ,sticky= "ew",  padx = 10,pady = 10)
    tk.Entry(form_frame).grid(row = 2 , column = 1 , padx = 10 , pady = 10)

    tk.Label(form_frame,text= " Class_name : ", font=("segoe ui" , 12 , 'bold')).grid(row = 3 , column = 0 , sticky= "ew", padx = 10,pady = 10)
    tk.Entry(form_frame).grid(row = 3, column = 1, padx = 10, pady = 10)

    tk.Label(form_frame , text = "Time :" , font= ("segoe ui" , 12 , "bold")).grid(row = 4 , column = 0,sticky = "ew", padx = 10,pady = 10)
    tk.Entry(form_frame).grid(row = 4 , column = 1 , padx = 10, pady = 10)

    tk.Label(form_frame , text = "Amount : " , font=("segoe ui" , 12 , 'bold')).grid(row = 5 , column = 0 ,sticky= "ew",  padx = 10,pady = 10)
    tk.Entry(form_frame).grid(row = 5 , column = 1 , padx = 10 , pady = 10)

    Add_Fees_button = tk.Button(form_frame , text = "   OK   " , font=('segoe ui' , 14 , 'bold ') , bg  = "lightblue").grid(row = 6 , column = 1  , columnspan = 2 , padx = 10 )


def show_form_classes():

    Classes_form = tk.Frame(content_Frame , bg = "white")
    Classes_form.grid(row = 0 , column = 0 , sticky = "nsew")
    Classes_form.rowconfigure(1, weight=1)
    Classes_form.columnconfigure(0, weight=1)

    Classes_header = tk.Frame(Classes_form , bg = "lightblue")
    Classes_header.grid(row = 0 , column = 0 , sticky = "ew")
    Classes_header.columnconfigure(0, weight=1)


    form_frame = tk.Frame(Classes_form , bg = "white")
    form_frame.grid(row = 1 , column = 0 ,sticky = "nw")

    tk.Label(Classes_header , text = " Class Registration " , font=('segoe ui ', 25 , 'bold ' ), bg = "lightblue" ).grid(row = 0 , column = 0 ,sticky = "nw")

    tk.Label(form_frame, text = "Teacher_id:" , font = ("segoe ui" , 12, "bold")).grid(row = 1 , column = 0 , sticky= "ew",padx = 10,pady = 10)
    tk.Entry(form_frame).grid(row = 1 , column = 1 , padx = 10, pady = 10)

    tk.Label(form_frame, text = "Class_name:", font = ("segoe ui" , 12, "bold") ).grid(row = 2 , column = 0 , sticky= "ew",padx = 10,pady = 10)
    tk.Entry(form_frame).grid(row = 2 , column = 1 , padx = 10, pady = 10)

    tk.Label(form_frame , text = "  Room_number : " , font = ("segoe ui" , 12, "bold")).grid(row = 3 , column = 0 ,sticky= "ew", padx = 10,pady = 10)
    tk.Entry(form_frame).grid(row = 3 , column = 1 , padx = 10, pady = 10)

    tk.Label(form_frame , text = " Time : ", font = ("segoe ui" , 12, "bold")).grid(row = 4 , column = 0 ,sticky= "ew", padx = 10,pady = 10)
    tk.Entry(form_frame).grid(row = 4 , column = 1 , padx = 10, pady = 10)


    Add_classes_button = tk.Button(form_frame , text = " add class " , font = ( "sego ui " , 12, 'bold'), bg = "lightblue").grid(row = 6 , column = 0, columnspan = 2 )

def show_form_setting():

    settings_form = tk.Frame(content_Frame , bg = "white")
    settings_form.grid(row = 0 , column = 0 , sticky = "nsew")
    settings_form.rowconfigure(1, weight=1)
    settings_form.columnconfigure(0, weight=1)

    settings_header = tk.Frame(settings_form , bg = "lightblue")
    settings_header.grid(row= 0 , column = 0 , sticky = "ew")
    settings_header.columnconfigure(0, weight=1)

    form_frame = tk.Frame(settings_form , bg = "white")
    form_frame.grid(row = 1 , column = 0 , sticky = "nw")

    tk.Label(settings_header, text = "   Setting   " , font = ("segoe ui" , 28 , "bold") , bg = "lightblue").grid(row = 0 , column = 0 , sticky = "nw")

    tk.Label(form_frame , text = " General Setting  " , font = ("segoe ui " , 18 , "bold")).grid(row = 0 , column = 0 , sticky="nw" )

    tk.Label(form_frame , text = " School_name : ", font = ("segoe ui" , 12, "bold")).grid(row = 2 , column = 0 ,sticky="ew", padx = 10,pady = 10)
    tk.Entry(form_frame).grid(row = 2 , column = 1 , padx = 10, pady = 10)

    tk.Label(form_frame , text = " Professor_name : ", font = ("segoe ui" , 12, "bold")).grid(row = 3 , column = 0 ,sticky="ew", padx = 10,pady = 10)
    tk.Entry(form_frame).grid(row = 3 , column = 1 , padx = 10, pady = 10)

    tk.Label(form_frame , text = " Phone_no : ", font = ("segoe ui" , 12, "bold")).grid(row = 4 , column = 0 ,sticky="ew", padx = 10,pady = 10)
    tk.Entry(form_frame).grid(row = 4 , column = 1 , padx = 10, pady = 10)

    tk.Label(form_frame , text = " User & security " , font= ("segoe ", 18 , 'bold') ).grid(row = 5 , column = 0 , sticky = "nw" )

    tk.Label(form_frame, text = " Username : " , font = ("segoe ui" , 12, "bold")).grid(row = 6 , column = 0 ,sticky="ew", padx = 10,pady = 10)
    tk.Entry(form_frame).grid(row = 6 , column = 1 , padx = 10, pady = 10)

    tk.Label(form_frame , text = " Password : ", font = ("segoe ui" , 12, "bold") ).grid(row = 7 , column = 0 ,sticky="ew", padx = 10,pady = 10)
    tk.Entry(form_frame).grid(row = 7 , column = 1 , padx = 10, pady = 10)

    username_security_Ok_button= tk.Button(form_frame , text = "    Save    " , font = ("segoe ui " , 12, 'bold' ) , bg = "lightblue").grid(row = 8 , column = 0, columnspan = 2 )

root.mainloop()