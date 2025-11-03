import sqlite3

#create a database connection
conn = sqlite3.connect("library.db")

cx = conn.cursor()

#create tables
cx.execute(
    """
CREATE TABLE IF NOT EXISTS books(
id INTEGER PRIMARY KEY,
title TEXT,
author TEXT,
publication_date TEXT,
isb TEXT
);
    """
)

cx.execute(
    """
CREATE TABLE members(
id INTEGER PRIMARY KEY,
name TEXT,
email TEXT,
join_date TEXT
);
    """
)
cx.execute(
    """
CREATE TABLE borrowings(
id INTEGER PRIMARY KEY,
book_id INTEGER,
member_id INTEGER,
borrow_date TEXT,
return_date TEXT,
FOREIGN KEY(book_id) REFERENCES books(id),
FOREIGN KEY(member_id) REFERENCES members(id)
);
    """
)
cx.execute(
    """
CREATE TABLE fines(
id INTEGER PRIMARY KEY,
borrowing_id INTEGER,
amount REAL,
paid INTEGER,
FOREIGN KEY(borrowing_id) REFERENCES borrowings(id)
);
    """
)
cx.execute(
    """
CREATE TABLE author(
id INTEGER PRIMARY KEY,
name TEXT,
birth_date TEXT,
nationality TEXT
);
    """
)
cx.execute(
    """
CREATE TABLE book_copies(
id INTEGER PRIMARY KEY,
book_id INTEGER,
copy_number INTEGER,
status ENUM('available', 'borrowed', 'reserved'),
FOREIGN KEY(book_id) REFERENCES books(id)
);
    """
)

def insert_books(title,author,pub_date,isbn):
    cx.execute(
    """
    INSERT INTO books (title,author,publication_date,isbn) VALUES(?,?,?,?)
    """,(title,author,pub_date,isbn)
    )

    conn.commit()


conn.commit()
conn.close()