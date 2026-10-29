# import keyword
# print(keyword.kwlist)

# def method():
#     print('hi Mohammad ayub this is your first method')
#
# method()
#
# def method1(id , name , salary ):
#     print('this is method 1 ')
#     print('thid is your id : ' , id)
#     print('this is your name : ' , name )
#     print('your salary is : ' , salary)
#
# # method1(12,'ayub' , 300)
#
# def method2(id = 122 , name = 'Mohammad' , salary = 200):
#     print('this is method 2 ')
#     print('this is your id : ' , id)
#     print('this is your name : ' , name )
#     print('your salary is : ' , salary )
#
# #method2(23, 'Mudasir ahmad' , 350)
#
# def method3(id , name ,  salary = 200 ,):
#     print('this is method 3 ')
#     print('this is your id : ' , id)
#     print('this is your name : ' , name)
#     print('your salary is : ' , salary)
#
# method3(2,'Samiullah ')
#
# name = input('enter any name : ')
# def outer ():
#     last_name =input(f'enter your last name dear {name} : ')
#     print('hellow dear : ' , name , "_" , last_name )
#
#     def inner ():
#         class_name= 'c++'
#         print('welcome to this class : ',  class_name)
#     inner()
# outer()
# print(name)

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

# name = "Mohammad ayub"
# print(name.count('a'))
# print(name.find('y'))
# print(len(name))
# print(name.index('m'))
#
# name1 = 'waris'
# print('----------------------------------')
# print(name1 == name)
# print(name is name1)
# print(name is not name1)
#
# print("i will try every day more")

# name = input("enter any name : ")
# # print("that name has ",len(name) , 'characters')
# select = input('select any character of your name : ')
# print("this character index is " , name.find(select) )




