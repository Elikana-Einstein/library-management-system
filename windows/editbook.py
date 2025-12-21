from tkinter import ttk,messagebox
from database import edit_books
class BookEdit:
    def __init__(self,master,data):
        self.master = master
        self.data  = data
        self.master.title("Edit book")
        self.master.geometry("400x300")
        
        ttk.Label(master, text="Edit Book", font=("Arial", 14)).grid(row=0, column=0, columnspan=2, pady=10)

        ttk.Label(master, text="Title:").grid(row=1, column=0, padx=10, pady=5, sticky="e")
        self.title = ttk.Entry(master)
        self.title.grid(row=1, column=1, padx=20, pady=5)
        self.title.insert(0,data[1])

        ttk.Label(master, text="Author:").grid(row=2, column=0, padx=10, pady=5, sticky="e")
        self.author = ttk.Entry(master)
        self.author.grid(row=2, column=1, padx=10, pady=5)
        self.author.insert(0,data[2])

        ttk.Label(master, text="Publication Date:").grid(row=3, column=0, padx=10, pady=5, sticky="e")
        self.pb_date = ttk.Entry(master)
        self.pb_date.grid(row=3, column=1, padx=10, pady=5)
        self.pb_date.insert(0,data[3])

        ttk.Label(master, text="Genre:").grid(row=4, column=0, padx=10, pady=5, sticky="e")
        self.genre = ttk.Entry(master)
        self.genre.grid(row=4, column=1, padx=10, pady=5)
        self.genre.insert(0,data[4])
        self.id = data[0]
        ttk.Label(master, text="ISBN:").grid(row=5, column=0, padx=10, pady=5, sticky="e")
        self.isbn = ttk.Entry(master)
        self.isbn.grid(row=5, column=1, padx=10, pady=5)
        self.isbn.insert(0,data[5])

        ttk.Button(master, text="Edit Book", command=self.edit_book).grid(row=7, column=0, columnspan=2, pady=15)
        ttk.Button(master, text="Quit", command=self.quit).grid(row=7, column=3, columnspan=2, pady=15)


    def edit_book(self):
        id = self.id
        title = self.title.get()
        author = self.author.get()
        pb_date = self.pb_date.get()
        isbn = self.isbn.get()
        genre = self.genre.get()

        if id and title and author and pb_date and isbn and genre:
            edit_books(id,title, author, pb_date,genre, isbn)
            messagebox.showinfo("Success", "Book edited successfully!")
            
            self.master.destroy()
            
        else:
            messagebox.showwarning("Missing Info", "Please fill all fields.")
   
    def quit(self):
        self.master.destroy()