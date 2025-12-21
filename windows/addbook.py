from tkinter import ttk,messagebox
from utils import Repetition
import tkinter as tk
from database import insert_books

class AddBookWindow(Repetition):
    def __init__(self, master):
        self.master = master
        self.master.title("Add Book")
        self.master.geometry("400x300")

        ttk.Label(master, text="Add New Book", font=("Arial", 14)).grid(row=0, column=0, columnspan=2, pady=10)

        ttk.Label(master, text="Title:").grid(row=1, column=0, padx=10, pady=5, sticky="e")
        self.title = ttk.Entry(master)
        self.title.grid(row=1, column=1, padx=20, pady=5)

        ttk.Label(master, text="Author:").grid(row=2, column=0, padx=10, pady=5, sticky="e")
        self.author = ttk.Entry(master)
        self.author.grid(row=2, column=1, padx=10, pady=5)

        ttk.Label(master, text="Publication Date:").grid(row=3, column=0, padx=10, pady=5, sticky="e")
        self.pb_date = ttk.Entry(master)
        self.pb_date.grid(row=3, column=1, padx=10, pady=5)

        ttk.Label(master, text="Genre:").grid(row=4, column=0, padx=10, pady=5, sticky="e")
        self.genre = ttk.Entry(master)
        self.genre.grid(row=4, column=1, padx=10, pady=5)

        ttk.Label(master, text="ISBN:").grid(row=5, column=0, padx=10, pady=5, sticky="e")
        self.isbn = ttk.Entry(master)
        self.isbn.grid(row=5, column=1, padx=10, pady=5)

        ttk.Button(master, text="Add Book", command=self.add_book).grid(row=6, column=0, columnspan=2, pady=15)
        ttk.Button(master, text="Back", command=self.go_back).grid(row=6, column=3, columnspan=2, pady=15)

    def add_book(self):
        title = self.title.get()
        author = self.author.get()
        pb_date = self.pb_date.get()
        isbn = self.isbn.get()
        genre = self.genre.get()

        if title and author and pb_date and isbn and genre:
            insert_books(title, author, pb_date,genre, isbn)
            messagebox.showinfo("Success", "Book added successfully!")
            self.master.destroy()
            root = tk.Tk()
            AddBookWindow(root)
            root.mainloop()
        else:
            messagebox.showwarning("Missing Info", "Please fill all fields.")



