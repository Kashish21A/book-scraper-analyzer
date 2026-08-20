"""
database.py
------------
SQLite database ke saath kaam karne ke liye.
SQLite Python ka built-in module hai, isliye alag se install
karne ki zaroorat nahi hai.
"""

import sqlite3

DB_NAME = "books.db"


def create_table():
    """Books table banata hai (agar pehle se nahi hai to)."""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            price REAL,
            rating INTEGER,
            availability TEXT
        )
    """)

    conn.commit()
    conn.close()


def insert_books(books):
    """
    books: list of dictionaries (scraper.py se aata hai)
    Sabko database me insert karta hai.
    """
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    for book in books:
        cursor.execute("""
            INSERT INTO books (title, price, rating, availability)
            VALUES (?, ?, ?, ?)
        """, (book["title"], book["price"], book["rating"], book["availability"]))

    conn.commit()
    conn.close()
    print(f"{len(books)} books database me save ho gayi!")


def fetch_all_books():
    """Database se saara data nikaal kar deta hai."""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM books")
    rows = cursor.fetchall()
    conn.close()
    return rows


def clear_table():
    """Testing ke dauran table khali karne ke liye (optional helper)."""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM books")
    conn.commit()
    conn.close()
