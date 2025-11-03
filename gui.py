import tkinter as tk
from tkinter import messagebox
from database import insert_books
class LoginWindow:
    def __init__(self, master):
        self.master = master
        self.master.title("Login")
        
        tk.Label(master, text="Username:").pack()
        self.entry_user = tk.Entry(master)
        self.entry_user.pack()
        
        tk.Label(master, text="Password:").pack()
        self.entry_pass = tk.Entry(master, show="*")
        self.entry_pass.pack()
        
        tk.Button(master, text="Login", command=self.login).pack()
        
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
        self.master.title("Main Application")
        
        tk.Label(master, text="Main Application Window").pack()
        
        tk.Button(master, text="Add a book", command=self.open_add_book).pack()
        tk.Button(master, text="View books", command=self.open_view_books).pack()
        tk.Button(master, text="Manage members", command=self.open_manage_members).pack()
        tk.Button(master, text="Issue book", command=self.open_issue_book).pack()
        tk.Button(master, text="Quit", command=master.quit).pack()

    def open_add_book(self):
        self.master.destroy()
        root = tk.Tk()
        AddBookWindow(root)
        root.mainloop()

    def open_view_books(self):
        self.master.destroy()
        root = tk.Tk()
        AddBookWindow(root)
        root.mainloop()

    def open_manage_members(self):
        self.master.destroy()
        root = tk.Tk()
        AddBookWindow(root)
        root.mainloop()
    def open_issue_book(self):
        self.master.destroy()
        root = tk.Tk()
        AddBookWindow(root)
        root.mainloop()
class AddBookWindow:
    def __init__(self,master):
        self.master = master
        self.master.title("Add book Window")

        tk.Label(master,text=('Add Book window')).pack()


        tk.Label(master, text="Title:").pack()
        self.title = tk.Entry(master)
        self.title.pack()
        title = self.title.get()

        tk.Label(master, text="Author:").pack()
        self.author = tk.Entry(master)
        self.author.pack()
        author = self.author.get()
    

        tk.Label(master, text="Publication date:").pack()
        self.pb_date = tk.Entry(master)
        self.pb_date.pack()
        pb_date = self.pb_date.get()

        tk.Label(master, text="Isbn:").pack()
        self.isbn = tk.Entry(master)
        self.isbn.pack()
        isbn = self.isbn.get()

        tk.Button(master,text="Add" ,command=insert_books(title,author,pb_date,isbn) ,bg='red').pack()

    def addBook(self):
        pass
        
class ViewBooks:
    pass

class ManageMembers:
    pass
class IssueBook:
    pass

if __name__ == "__main__":
    root = tk.Tk()
    LoginWindow(root)
    root.mainloop()
