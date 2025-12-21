import tkinter as tk
from tkinter import ttk
from tkinter import messagebox

class Navbar(ttk.Frame):
    def __init__(self, parent, controller=None, username="Guest"):
        super().__init__(parent)
        self.controller = controller
        self.username = username

        self.configure(style="Navbar.TFrame", padding=(10, 5))
        style = ttk.Style()
        style.configure("Navbar.TFrame", background="#2C3E50")
        style.configure("Navbar.TButton", font=("Segoe UI", 10, "bold"), padding=5)
        style.configure("Navbar.TLabel", background="#2C3E50", foreground="white", font=("Segoe UI", 11, "bold"))

        # --- Left side (App title or logo) ---
        title_label = ttk.Label(self, text="📚 Library System", style="Navbar.TLabel")
        title_label.pack(side="left", padx=20)

        # --- Right side (User info and controls) ---
        user_frame = ttk.Frame(self, style="Navbar.TFrame")
        user_frame.pack(side="right")

        ttk.Label(user_frame, text=f"👤 {self.username}", style="Navbar.TLabel").pack(side="left", padx=10)
        ttk.Button(user_frame, text="🏠 Home", style="Navbar.TButton", command=self.go_home).pack(side="left", padx=5)
        ttk.Button(user_frame, text="⚙️ Settings", style="Navbar.TButton", command=self.open_settings).pack(side="left", padx=5)
        ttk.Button(user_frame, text="🚪 Logout", style="Navbar.TButton", command=self.logout).pack(side="left", padx=5)

    # --- Methods for actions ---
    def go_home(self):
        if self.controller:
            self.controller.open_main_menu()
        else:
            messagebox.showinfo("Home", "Go to main menu")

    def open_settings(self):
        messagebox.showinfo("Settings", "Open settings window")

    def logout(self):
        if self.controller:
            self.controller.logout()
        else:
            messagebox.showinfo("Logout", "Logging out...")
