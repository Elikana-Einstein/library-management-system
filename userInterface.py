import tkinter as tk
from tkinter import ttk, messagebox

# from windows import viewbooks, addbook, issuebook, members, login

from utils import Repetition


class MainWindow:
    def __init__(self, master):
        self.master = master
        self.master.title("📚 Library System")
        self.master.state('zoomed')

        style = ttk.Style()
        style.configure("TButton",
                        font=("Segoe UI", 12, "bold"),
                        padding=10)
        style.configure("TLabel", font=("Segoe UI", 14, "bold"))

        main_frame = ttk.Frame(self.master, padding=40)
        main_frame.pack(expand=True)

        header_label = ttk.Label(
            main_frame,
            text="📖 Library Management System",
            font=("Arial", 24, "bold")
        )
        header_label.pack(pady=(0, 30))

        button_frame = ttk.Frame(main_frame)
        button_frame.pack()

        buttons = [
            ("➕ Add a Book", self.open_add_book),
            ("📚 View Books", self.open_view_books),
            ("👥 Manage Members", self.open_manage_members),
            ("📖 Issue Book", self.open_issue_book),
            ("🚪 Quit", self.logout)
        ]

        for i, (text, cmd) in enumerate(buttons):
            ttk.Button(button_frame, text=text, command=cmd,
                       width=25).grid(row=i, column=0, pady=10, padx=20, sticky="ew")

        ttk.Label(main_frame, text="Developed by Your Name © 2025",
                  font=("Segoe UI", 10, "italic")).pack(pady=(40, 0))

    # ------------------------------ NAVIGATION ------------------------------

    def open_add_book(self):
        self.master.destroy()
        import windows.addbook as addbook   
        root = tk.Tk()
        addbook.AddBookWindow(root)
        root.mainloop()

    def open_view_books(self):
        self.master.destroy()
        import windows.viewbooks as viewbooks  # ✅ FIXED
        root = tk.Tk()
        viewbooks.ViewBooks(root)  # ensure correct class name
        root.mainloop()

    def open_manage_members(self):
        self.master.destroy()
        import windows.members as members  # ✅ FIXED
        root = tk.Tk()
        members.ManageMembers(root)
        root.mainloop()

    def open_issue_book(self):
        self.master.destroy()
        import windows.issuebook as issuebook  # ✅ FIXED
        root = tk.Tk()
        issuebook.IssueBook(root)
        root.mainloop()

    def logout(self):
        self.master.destroy()
        import windows.login as login  # ✅ FIXED
        root = tk.Tk()
        login.LoginWindow(root)
        root.mainloop()

    
class Book(Repetition):
    def __init__(self, master):
        self.master = master
        self.master.state('zoomed')

    def edit(self):
        pass


if __name__ == "__main__":
    root = tk.Tk()
    import windows.login as login  # also moved here
    import windows.viewbooks as vb
    vb.ViewBooks(root)
    #login.LoginWindow(root)
    root.mainloop()
