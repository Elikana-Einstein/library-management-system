from database import getBooks,delete_books
import tkinter as tk
from tkinter import Tk,ttk,messagebox
from utils import Repetition
from windows.editbook import BookEdit
class ViewBooks(Repetition):
    def __init__(self, master):
        self.master = master
        self.master.state('zoomed')
        self.master.title("View Books")
        self.master.geometry("750x400")

        ttk.Label(master, text="📚 View Books", font=("Arial", 16, "bold")).grid(column=0, row=0, columnspan=6, pady=10)

        options = ["Classic", "Fantasy", "Science Fiction", "Dystopian", "Thriller", 
          "Romance", "Historical Fiction", "Adventure", "Mystery", "Horror"]
        
       
        selectedoption = tk.StringVar()
       
        # Buttons
        ttk.Button(master, text="🔙 Back", command=self.go_back).grid(column=0, row=1, padx=5, pady=5)
        tk.Button(master, text="📝 Edit", bg='lightgreen', command=self.edit).grid(column=1, row=1, padx=5, pady=5)
        tk.Button(master, text="❌ Delete", bg='lightcoral', command=self.delete).grid(column=2, row=1, padx=5, pady=5)
        self.search = tk.Entry(master,  bg='lightgrey', foreground='red')
        self.search.grid(column=3, row=1, padx=5, pady=5)
        self.search.bind("<KeyRelease>",self.search)
        
       
        #combobox = ttk.Combobox(self,values=options)
        #self.combobox['values']=self.options
        #combobox.grid(column=4, row=1, padx=5, pady=5)

        # Frame for Treeview
        frame = ttk.Frame(master)
        frame.grid(row=2, column=0, columnspan=6, padx=10, pady=10, sticky="nsew")

        # Treeview setup
        self.tree = ttk.Treeview(frame, selectmode="extended", columns=("No","Title","Author","Publish date","Genre","ISBN"))
        
        # Define columns
        self.tree.column("#0", width=0, stretch=tk.NO)
        self.tree.column("No", anchor=tk.CENTER, width=40)
        self.tree.column("Title", anchor=tk.W, width=200)
        self.tree.column("Author", anchor=tk.W, width=150)
        self.tree.column("Publish date", anchor=tk.CENTER, width=100)
        self.tree.column("Genre", anchor=tk.W, width=100)
        self.tree.column("ISBN", anchor=tk.CENTER, width=130)

        # Headings
        for col in ("No","Title","Author","Publish date","Genre","ISBN"):
            self.tree.heading(col, text=col, anchor=tk.CENTER)

        # Add striped row tags
        self.tree.tag_configure("evenrow", background="#F5F5F5")
        self.tree.tag_configure("oddrow", background="#E0F7FA")

        # Scrollbar
        scrollbar = ttk.Scrollbar(frame, orient="vertical", command=self.tree.yview)
        scrollbar.pack(side='right', fill='y')
        self.tree.configure(yscrollcommand=scrollbar.set)

        # Pack tree
        self.tree.pack(fill='both', expand=True)

        # Insert book data
        self.load_books()
    def search(self,event=None):
            #search_term = self.search.get()
            print('search_term')
            '''for item in self.tree.children():
                if search_term.lower() in self.tree.item(item)["values"][1].lower() or search_term.lower() in self.tree.item(item)["values"][2].lower():
                    self.tree.selection_set(item)
                    self.tree.focus(item)
                    break'''

    def load_books(self):
        rows = getBooks()
        for i, row in enumerate(rows):
            tag = "evenrow" if i % 2 == 0 else "oddrow"
            self.tree.insert("", tk.END, values=row, tags=(tag,))


    def delete(self):
        """Delete selected books"""
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("No selection", "Please select one or more rows to delete.")
            return
        
        confirm = messagebox.askyesno("Confirm Delete", f"Delete {len(selected)} selected book(s)?")
        if confirm:
            for item in selected:
                # Get book details
                values = self.tree.item(item, "values")
                delete_books(values[0])
                self.tree.delete(item)
            messagebox.showinfo("Deleted", "Selected book(s) deleted successfully.")

    def edit(self):
        """Edit selected book"""
        selected = self.tree.selection()
        if len(selected) != 1:
            messagebox.showwarning("Select One", "Please select exactly one row to edit.")
            return
        
        values = self.tree.item(selected[0], "values")
        
        popup = tk.Toplevel()
        BookEdit(popup,values)
    