import tkinter as tk

root = tk.Tk()
root.geometry("500x500")

root.title("SIMPLE CALCULATOR")

def classes():
    for button  in range(0,4):
        buttons = tk.Button(
            root,
            text = button,
            font = ("segoe ui ", 20 , "bold"),
            fg = "black",
            bg = "white",
        )
        buttons.grid(row=0, column=button )

    for button in range(4, 8):
        buttons = tk.Button(
            root,
            text=button,
            font=("segoe ui ", 20, "bold"),
            fg="black",
            bg="white",
        )
        buttons.grid(row=1, column=button)
    for button in range(8, 10):
        buttons = tk.Button(
            root,
            text=button,
            font=("segoe ui ", 20, "bold"),
            fg="black",
            bg="white",
        )
        buttons.grid(row=2, column=button)


classes()
root.mainloop()