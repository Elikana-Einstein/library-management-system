import tkinter as tk
class Repetition:
    def __init__(self,*args,**kwargs):
        pass
    def go_back(self):
        from userInterface import MainWindow
        self.master.destroy()
        root = tk.Tk()
        MainWindow(root)
        root.mainloop()