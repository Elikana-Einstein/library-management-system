import sqlite3
conn = sqlite3.connect("library.db")
cx = conn.cursor()

def create_tables():
    conn = sqlite3.connect("library.db")
    cx = conn.cursor()

    cx.execute("""
    CREATE TABLE IF NOT EXISTS books(
        id INTEGER PRIMARY KEY,
        title TEXT,
        author TEXT,
        publication_date TEXT,
        genre TEXT,
        isbn INTEGER
    );
    """)

    cx.execute("""
    CREATE TABLE IF NOT EXISTS members(
        id INTEGER PRIMARY KEY,
        f_name TEXT,
        l_name TEXT,
        email TEXT,
        gender TEXT,
        dob TEXT,
        join_date TEXT
    );
    """)

    cx.execute("""
    CREATE TABLE IF NOT EXISTS borrowings(
        id INTEGER PRIMARY KEY,
        book_id INTEGER,
        member_id INTEGER,
        borrow_date TEXT,
        return_date TEXT,
        FOREIGN KEY(book_id) REFERENCES books(id),
        FOREIGN KEY(member_id) REFERENCES members(id)
    );
    """)

    cx.execute("""
    CREATE TABLE IF NOT EXISTS fines(
        id INTEGER PRIMARY KEY,
        borrowing_id INTEGER,
        amount REAL,
        paid INTEGER,
        FOREIGN KEY(borrowing_id) REFERENCES borrowings(id)
    );
    """)

    cx.execute("""
    CREATE TABLE IF NOT EXISTS author(
        id INTEGER PRIMARY KEY,
        name TEXT,
        birth_date TEXT,
        nationality TEXT
    );
    """)

    cx.execute("""
    CREATE TABLE IF NOT EXISTS book_copies(
        id INTEGER PRIMARY KEY,
        book_id INTEGER,
        copy_number INTEGER,
        status TEXT CHECK(status IN ('available', 'borrowed', 'reserved')),
        FOREIGN KEY(book_id) REFERENCES books(id)
    );
    """)

    cx.execute("""
    CREATE TABLE IF NOT EXISTS user(
        id INTEGER PRIMARY KEY,
        username TEXT,
        password TEXT,
        role TEXT 
    );
    """)

    conn.commit()
    conn.close()
    """

  
import json
with open("dummy.json") as f:
    data = json.load(f)
     
    """ 

def insert_books(title,author,year,genre,isbn):
    cx.execute("""
    INSERT INTO books (title, author, publication_date,genre, isbn)
    VALUES (?, ?, ?, ?,?)
    """, (title, author,year, genre ,isbn))

    conn.commit()
    conn.close()

def edit_books(id,title,author,year,genre,isbn):
    cx.execute("""
    UPDATE  books SET title = ?, author = ?, publication_date = ?,genre = ?, isbn = ? WHERE id = ?
    
    """, (title, author,year, genre ,isbn,id))

    conn.commit()

def getBooks():
    cx.execute(
    """SELECT * FROM books
    """
    )

    rows = cx.fetchall()

    return rows

def getMembers():
    cx.execute(
    """SELECT * FROM members
    """
    )
    rows  = cx.fetchall()
    print(rows)
    return rows
import hashlib
def create_account(username,password,role):
    hashed_password = hashlib.sha256(password.encode()).hexdigest()
    cx.execute(
    """INSERT INTO user(username,password,role)
        VALUES(?,?,?)
    """,(username,hashed_password,role)
    )
   
    conn.commit()
    
def login(username,password):
    hashed_password = hashlib.sha256(password.encode()).hexdigest()
    
    cx.execute(
    """SELECT password FROM user  WHERE username = ?
    """,(username,)
    )
    result = cx.fetchone()
    if result:
        if result[0] == hashed_password:
            return True
        return False
    return False

def get_book_title(id):
    
        cx.execute(
        """SELECT title FROM books WHERE id = ?
        """,(id,)
        )
        results = cx.fetchone()
        if results:
            return results
        return False
    
    
def get_member_name(id):
    cx.execute(
    """SELECT name FROM members WHERE id = ?
    """,(id,)
    )
    results = cx.fetchone()
    if results:
        return results
    return False
   

def delete_books(id):
    cx.execute(
    """DELETE FROM books WHERE id = ?
    """,(id,)
    )
    conn.commit()

def delete_member(id):
    cx.execute(
    """DELETE FROM members WHERE id =?
    """,(id,)
    )
    conn.commit()