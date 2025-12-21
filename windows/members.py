import tkinter as tk
from tkinter import ttk,messagebox
from database import getMembers,delete_member
from utils import Repetition
class ManageMembers(Repetition):
    def __init__(self,master):
        self.master = master
        self.master.state('zoomed')
        self.master.title("View Books")
        self.master.geometry("750x400")

        # Buttons
        ttk.Button(master, text="🔙 Back", command=self.go_back).grid(column=0, row=1, padx=5, pady=5)
        tk.Button(master, text="📝 Edit", bg='lightgreen', command=self.edit).grid(column=1, row=1, padx=5, pady=5)
        tk.Button(master, text="❌ Delete", bg='lightcoral', command=self.delete).grid(column=2, row=1, padx=5, pady=5)
        self.search = tk.Entry(master,  bg='lightgrey', foreground='red')
        self.search.grid(column=3, row=1, padx=5, pady=5)
        self.search.bind("<KeyRelease>",self.search)

          # Frame for Treeview
        frame = ttk.Frame(master)
        frame.grid(row=2, column=0, columnspan=6, padx=10, pady=10, sticky="nsew")

        # Treeview setup
        self.tree = ttk.Treeview(frame, selectmode="extended", columns=("No","","First Name","Last Name","DOB","age","Gender"))
        
        # Define columns
        self.tree.column("#0", width=0, stretch=tk.NO)
        self.tree.column("No", anchor=tk.CENTER, width=40)
        self.tree.column("First Name", anchor=tk.W, width=200)
        self.tree.column("Last Name", anchor=tk.W, width=150)
        self.tree.column("DOB", anchor=tk.CENTER, width=100)
        self.tree.column("age", anchor=tk.W, width=100)
        self.tree.column("Gender", anchor=tk.CENTER, width=130)

        # Headings
        for col in ("No","","First Name","Last Name","DOB","age","Gender"):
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

    def load_members(self):
        rows  = getMembers()
        for i,rows in enumerate(rows):
            tag = 'evenrow' if i%2 == 0 else 'oddrow'
            self.tree.insert(" ",tk.END , values=rows,tags=(tag,))
    def edit(self):
        pass
    def delete(self):
        selected =  self.tree.selection()
        if not  selected:
            messagebox.showwarning("No selection", "Please select one or more items")
            return
        else:
            confirm = messagebox.askyesno(f"Are you sure you want to delete the following {len(selected)} items")

            if confirm:
                for item in selected:
                    values = self.tree.item(item,'values')

                    


