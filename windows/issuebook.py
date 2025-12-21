from utils import Repetition
from tkinter import ttk
from database import get_book_title,get_member_name
class IssueBook(Repetition):
    def __init__(self, master):
        self.master = master
        self.master.state('zoomed')

        self.master.title("Issue Book")
        self.master.geometry("400x300")
        ttk.Button(master, text="Back", command=self.go_back).grid(row=0, column=2, columnspan=2, pady=10)
        ttk.Button(self.master, text="Add Book", command=self.issue_book).grid(row=5, column=0, columnspan=2, pady=15)



        ttk.Label(master, text="Issue Book", font=("Arial", 14)).grid(row=0, column=0, columnspan=2, pady=10)
        #book id field
        ttk.Label(self.master, text="Book_id:").grid(row=1, column=0, padx=10, pady=5, sticky="e")
        self.bid = ttk.Entry(self.master)
        self.bid.grid(row=1, column=1, padx=20, pady=5)
        self.bid.bind("<FocusOut>",  self.fill_book_name)
        
        #member id field
        ttk.Label(self.master, text="Member_id:").grid(row=2, column=0, padx=10, pady=5, sticky="e")
        self.mid = ttk.Entry(self.master)
        self.mid.grid(row=2, column=1, padx=10, pady=5)
        self.mid.bind("<FocusOut>",  self.fill_member_name)

        #book title field
        ttk.Label(self.master, text="Book title:").grid(row=3, column=0, padx=10, pady=5, sticky="e")
        self.title = ttk.Entry(self.master)
        self.title.grid(row=3, column=1, padx=10, pady=5)

        #member name field
        ttk.Label(self.master, text="Member name:").grid(row=4, column=0, padx=10, pady=5, sticky="e")
        self.member = ttk.Entry(self.master)
        self.member.grid(row=4, column=1, padx=10, pady=5)

        ttk.Button(self.master, text="Back", command=self.go_back).grid(row=5, column=3, columnspan=2, pady=15)

        
    def issue_book(self):
        bid_value = self.bid.get()
        member_value = self.member.get()
        mid_value = self.mid.get()
        title_value = self.title.get()
        print(mid_value,title_value,bid_value,member_value,"hey")
    
    def fill_book_name(self,event=None):
        bid_value = self.bid.get()
        res = get_book_title(bid_value)
        if res:
            self.title.insert(0,res[0])
        else:
            self.title.insert(0,'Book id does not exist')
            self.bid.config(foreground='red')

    def fill_member_name(self,event = None):
        mid_value = self.mid.get()
        res = get_member_name(mid_value)
        if res:
            self.member.insert(0,res[0])
        else:
            self.member.insert(0,'Member id does not exist')
            self.mid.config(foreground='red')
        
        