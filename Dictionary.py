import tkinter as tk
from typing import Self

root = tk.Tk()

root.geometry("800x600")
root.title(" Pashto Dictionary")
root.rowconfigure(1, weight=1)
root.columnconfigure(0, weight=1)

header_frame = tk.Frame(root)
header_frame.grid(row = 0, column = 0, sticky = "nsew")
header_frame.rowconfigure(0, weight=1)
header_frame.columnconfigure(0, weight=1)

main_frame = tk.Frame(root)
main_frame.grid(row = 1, column = 0, sticky = "nsew")


header = tk.Label(
    header_frame,
    text = "Pashto Dictionary",
    bg = "green",
    fg = "white",
    font = ("segoe ui" , 20 , "bold")
)
header.grid(row = 0 , column = 0 , sticky = "ew")
header.rowconfigure(0, weight=1)

label = tk.Label(
    main_frame ,
    text = "  Enter a Word : ",
    bg = "green",
    fg = "white",
    font = ("segoe ui" , 14, "bold")
)
label.grid(row = 1 , column = 0 , pady = 4 , padx = 5 , sticky = "ns" )

entry = tk.Entry(
     main_frame
 )
entry.grid(row = 1, column = 1 , padx = 5 )

button = tk.Button(
     main_frame,
     text = "     Search     ",
     bg = "green",
     fg = "white",
     font = ("segoe ui" , 13 , "bold"),
     command = lambda:search()
      )
button.grid(row = 2 , column = 1 , padx = 5 , pady = 5 , sticky = "ns" )

myDictionary = {
    "education": "تعلیم",
    "learn": "زده کړه",
    "lesson": "درس",
    "center": "مرکز"
}



# method for searching in Dictionary to fing the meaning of words

def search():
    for key ,value in myDictionary.items():
         if entry.get() == key:
             display_label = tk.Label(
                 main_frame,
                 text = f"{key} : {value}",
                 bg = "green",
                 fg = "white",
                 font = ("segoe ui" , 12 , "bold")
             )
             display_label.grid(row = 3 , column = 2 , padx = 5 , pady = 5)
             break
    else  :
      display_label = tk.Label(
        main_frame,
        text = "this word does not exist in Dictionary",
        bg = "red",
        fg = "white",
        font = ("segoe ui" , 12 , "bold")
    )
      display_label.grid(row = 3 , column = 2 , padx = 5 , pady = 5)

# this button can to dispaly all words of Dictionary
show_Dictionary_words_button = tk.Button(
    main_frame,
    text = " Show Words  ",
    bg = "green",
    fg = "white",
    font = ("segoe ui" , 13 , "bold"),
    command = lambda: show_words()
)
show_Dictionary_words_button.grid(row = 2 , column = 0 , padx = 5 , pady = 4 , sticky = "ns" )

# this method use to display whole Dictionary by pressing dictionary button
def show_words():
    text = tk.Text(
        main_frame,
        fg="Black",
        bg="white",
        font=("segoe ui", 12, "bold")
    )
    text.grid(row=6, column=1, padx=5, pady=10)

    text.delete("1.0", tk.END)

    for key, value in myDictionary.items():
       text.insert("end" , f"{key} : {value}\n")


root.mainloop()