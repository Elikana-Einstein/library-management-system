from tkinter import ttk,messagebox
import tkinter as tk
from database import create_account,login
from userInterface import MainWindow

class LoginWindow(tk.Frame):
    def __init__(self, master):
        self.master = master
        self.master.state('zoomed')  # ✅ Open maximized window (Windows only)

        self.mode = True
        self.createWidget()
        
    def createWidget(self):
        for widget in self.master.winfo_children():
            widget.destroy()

        if self.mode:
            self.master.title("Login")
        self.master.title("Create account")
        self.master.geometry("300x150")
        if self.mode:
            ttk.Label(self.master, text="Username:").grid(row=0, column=0, padx=10, pady=5, sticky="w")
            self.entry_user = ttk.Entry(self.master)
            self.entry_user.grid(row=0, column=1, padx=10, pady=5)

            ttk.Label(self.master, text="Password:").grid(row=1, column=0, padx=10, pady=5, sticky="w")
            self.entry_pass = ttk.Entry(self.master, show="*")
            self.entry_pass.grid(row=1, column=1, padx=10, pady=5)
        else:
            ttk.Label(self.master, text="Username:").grid(row=0, column=0, padx=10, pady=5, sticky="w")
            self.entry_c_user = ttk.Entry(self.master)
            self.entry_c_user.grid(row=0, column=1, padx=10, pady=5)

            ttk.Label(self.master, text="Password:").grid(row=1, column=0, padx=10, pady=5, sticky="w")
            self.entry_c_pass = ttk.Entry(self.master, show="*")
            self.entry_c_pass.grid(row=1, column=1, padx=10, pady=5)

            ttk.Label(self.master, text="Confirm Password:").grid(row=2, column=0, padx=10, pady=5, sticky="w")
            self.entry_co_pass = ttk.Entry(self.master, show="*")
            self.entry_co_pass.grid(row=2, column=1, padx=10, pady=5)

            options = ["User","Admin"]
            self.selectedOption = tk.StringVar()
            ttk.Label(self.master, text="Role:").grid(row=3, column=0, padx=10, pady=5, sticky="w")
            combobox = ttk.Combobox(self.master,textvariable=self.selectedOption)
            combobox["values"] = options
            combobox.grid(row=3 ,column=1,columnspan=2)

        ttk.Button(self.master, text="Login", command=self.login).grid(row=4, column=0, columnspan=2, pady=10)
        ttk.Button(self.master, text="Create Account", command=self.createAccount).grid(row=4, column=4, columnspan=2, pady=10)
    def login(self):
        if self.mode:
            
            username = self.entry_user.get()
            password = self.entry_pass.get()

            
            res = login(username,password)
            if res:
                messagebox.showinfo("Login Successful", "Welcome!")
                self.master.destroy()
                root = tk.Tk()
                MainWindow(root)
                root.mainloop()
            else:
                messagebox.showerror("Login Failed", "Invalid credentials")
        else:
            self.mode = not self.mode
            self.createWidget()
    def createAccount(self):
        if  self.mode:
            self.mode = not self.mode
            self.createWidget()
        else:
            username = self.entry_c_user.get()
            password1 = self.entry_c_pass.get()
            password2 =self.entry_co_pass.get()
            role =self.selectedOption.get()
            print(password1,password2)
            if password1 == password2:
                create_account(username,password2,role)
                self.mode = not self.mode
                self.createWidget()
            else:
                messagebox.showerror("Password doesn`t match")