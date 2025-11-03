import tkinter as tk
from tkinter import ttk, messagebox
#from database import insert_books

class LoginWindow:
    def __init__(self, master):
        self.master = master
        self.master.title("Login")
        self.master.geometry("300x150")

        ttk.Label(master, text="Username:").grid(row=0, column=0, padx=10, pady=5, sticky="w")
        self.entry_user = ttk.Entry(master)
        self.entry_user.grid(row=0, column=1, padx=10, pady=5)

        ttk.Label(master, text="Password:").grid(row=1, column=0, padx=10, pady=5, sticky="w")
        self.entry_pass = ttk.Entry(master, show="*")
        self.entry_pass.grid(row=1, column=1, padx=10, pady=5)

        ttk.Button(master, text="Login", command=self.login).grid(row=2, column=0, columnspan=2, pady=10)

    def login(self):
        username = self.entry_user.get()
        password = self.entry_pass.get()

        if username == "admin" and password == "password":
            messagebox.showinfo("Login Successful", "Welcome!")
            self.master.destroy()
            root = tk.Tk()
            MainWindow(root)
            root.mainloop()
        else:
            messagebox.showerror("Login Failed", "Invalid credentials")

class MainWindow:
    def __init__(self, master):
        self.master = master
        self.master.title("Library System")
        self.master.geometry("300x250")

        ttk.Label(master, text="Main Menu", font=("Arial", 14)).pack(pady=10)

        ttk.Button(master, text="Add a Book", command=self.open_add_book).pack(pady=5)
        ttk.Button(master, text="View Books", command=self.open_view_books).pack(pady=5)
        ttk.Button(master, text="Manage Members", command=self.open_manage_members).pack(pady=5)
        ttk.Button(master, text="Issue Book", command=self.open_issue_book).pack(pady=5)
        ttk.Button(master, text="Quit", command=master.quit).pack(pady=10)

    def open_add_book(self):
        self.master.destroy()
        root = tk.Tk()
        AddBookWindow(root)
        root.mainloop()

    def open_view_books(self):
        self.master.destroy()
        root = tk.Tk()
        ViewBooks(root)
        root.mainloop()

    def open_manage_members(self):
        self.master.destroy()
        root = tk.Tk()
        ManageMembers(root)
        root.mainloop()

    def open_issue_book(self):
        self.master.destroy()
        root = tk.Tk()
        IssueBook(root)
        root.mainloop()

class AddBookWindow:
    def __init__(self, master):
        self.master = master
        self.master.title("Add Book")
        self.master.geometry("400x300")

        ttk.Label(master, text="Add New Book", font=("Arial", 14)).grid(row=0, column=0, columnspan=2, pady=10)

        ttk.Label(master, text="Title:").grid(row=1, column=0, padx=10, pady=5, sticky="e")
        self.title = ttk.Entry(master)
        self.title.grid(row=1, column=1, padx=10, pady=5)

        ttk.Label(master, text="Author:").grid(row=2, column=0, padx=10, pady=5, sticky="e")
        self.author = ttk.Entry(master)
        self.author.grid(row=2, column=1, padx=10, pady=5)

        ttk.Label(master, text="Publication Date:").grid(row=3, column=0, padx=10, pady=5, sticky="e")
        self.pb_date = ttk.Entry(master)
        self.pb_date.grid(row=3, column=1, padx=10, pady=5)

        ttk.Label(master, text="ISBN:").grid(row=4, column=0, padx=10, pady=5, sticky="e")
        self.isbn = ttk.Entry(master)
        self.isbn.grid(row=4, column=1, padx=10, pady=5)

        ttk.Button(master, text="Add Book", command=self.add_book).grid(row=5, column=0, columnspan=2, pady=15)

    def add_book(self):
        title = self.title.get()
        author = self.author.get()
        pb_date = self.pb_date.get()
        isbn = self.isbn.get()

        if title and author and pb_date and isbn:
            #insert_books(title, author, pb_date, isbn)
            messagebox.showinfo("Success", "Book added successfully!")
            self.master.destroy()
            root = tk.Tk()
            MainWindow(root)
            root.mainloop()
        else:
            messagebox.showwarning("Missing Info", "Please fill all fields.")

class ViewBooks:
    def __init__(self, master):
        self.master = master
        self.master.title("View Books")
        self.master.geometry("400x300")
        ttk.Label(master, text="View Books Window", font=("Arial", 14)).pack(pady=20)
        ttk.Button(master, text="Back", command=self.go_back).pack(pady=10)

    def go_back(self):
        self.master.destroy()
        root = tk.Tk()
        MainWindow(root)
        root.mainloop()

class ManageMembers:
    def __init__(self, master):
        self.master = master
        self.master.title("Manage Members")
        self.master.geometry("400x300")
        ttk.Label(master, text="Manage Members Window", font=("Arial", 14)).pack(pady=20)
        ttk.Button(master, text="Back", command=self.go_back).pack(pady=10)

    def go_back(self):
        self.master.destroy()
        root = tk.Tk()
        MainWindow(root)
        root.mainloop()

class IssueBook:
    def __init__(self, master):
        self.master = master
        self.master.title("Issue Book")
        self.master.geometry("400x300")
        ttk.Label(master, text="Issue Book Window", font=("Arial", 14)).pack(pady=20)
        ttk.Button(master, text="Back", command=self.go_back).pack(pady=10)

    def go_back(self):
        self.master.destroy()
        root = tk.Tk()
        MainWindow(root)
        root.mainloop()

if __name__ == "__main__":
    root = tk.Tk()
    LoginWindow(root)
    root.mainloop()
