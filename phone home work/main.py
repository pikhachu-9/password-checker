import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk 

def check_password():
    if password_entry.get() == "1234":
        show_apps()
    
    #give wrong code
    else:
        messagebox.showerror("Error", "Wrong Password")

def show_apps():
    for widget in root.winfo_children():
        widget.destroy()

    app1_img = ImageTk.PhotoImage(Image.open("app1.png").resize((50, 50)))
    app2_img = ImageTk.PhotoImage(Image.open("app2.png").resize((50, 50)))

    tk.Button(root, image=app1_img, command=lambda: print("App 1 Opened")).pack(pady=10)
    tk.Button(root, image=app2_img, command=lambda: print("App 2 Opened")).pack(pady=10)

    root.app1_img = app1_img
    root.app2_img = app2_img

root = tk.Tk()
root.title("Password Screen")
root.geometry("300x250")

tk.Label(root, text="Enter Password:").pack(pady=10)
password_entry = tk.Entry(root, show="*")
password_entry.pack(pady=5)
tk.Button(root, text="Submit", command=check_password).pack(pady=10)

root.mainloop()
