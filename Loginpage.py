import tkinter as tk
root = tk.Tk()

root.title(" Login Page ")
root.geometry("1000x650")
root.configure(background="white")
root.rowconfigure(1, weight=1)
root.columnconfigure(0, weight=1)

header_frame = tk.Frame(root )
header_frame.grid(row = 0, column = 0 , sticky = "nsew" )
header_frame.rowconfigure(0, weight=1)
header_frame.columnconfigure(0, weight=1)

main_frame= tk.Frame(
    root,
    background= "white"
)
main_frame.grid(row = 1, column = 0, sticky = "nsew")


header = tk.Label(
    header_frame ,
    text = " Users Login",
    font= ("segoe ui" , 15 , "bold"),
    fg = "white" ,
    bg = "green"

     )
header.grid(row = 0, column = 0 , sticky = "ew")
header_frame.rowconfigure(1, weight=1)

username_label = tk.Label(
    main_frame,
    text = " Username : ",
    font= ("segoe ui" , 15 , "bold"),
    fg = "white" ,
    bg = "green"
)
username_label.grid(row = 0, column = 0 , pady = 5 , padx = 5)
username_entry = tk.Entry(
    main_frame,
    font = ("segoe ui" , 12 , "bold")
)

username_entry.grid(row = 0, column = 1 , pady = 5 , padx = 5)

password_label = tk.Label(
    main_frame,
    text = " Password : ",
    font= ("segoe ui" , 15 , "bold"),
    fg = "white" ,
    bg = "green"
)
password_label.grid(row = 1, column = 0, pady = 5 , padx = 5)

entry_password = tk.Entry(
    main_frame,
    font = ("segoe ui" , 12 , "bold")
)
entry_password.grid(row = 1, column = 1, pady = 5 , padx = 5)

username= "Mohammadayub"
password = "ayub1234"

def Login():
            if username_entry == username and entry_password == password:
               label = tk.Label(
        main_frame,
        text = " you logined successfully  ",
        font= ("segoe ui" , 12 , "bold"),
        fg = "white" ,
        bg = "green"
    )
               label.grid(row = 7, column = 4, pady = 5 , padx = 5)
            elif  username_entry != username or entry_password != password:
             label = tk.Label(
            main_frame,
            text = " wrong username or password ",
            font= ("segoe ui" , 15 , "bold"),
            fg = "black" ,
            bg = "Red"

        )
             label.grid(row = 7, column = 4, pady = 5 , padx = 5)

button_login = tk.Button(
    main_frame,
    text = " Login ",
    font = ("segoe ui" , 15 , "bold"),
    fg = "white" ,
    bg = "green",
    command = lambda : Login()
)
button_login.grid(row = 2, column = 3, pady = 5 , padx = 5)

root.mainloop()