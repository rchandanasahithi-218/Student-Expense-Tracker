import sqlite3
from pathlib import Path

DB = Path("library.db")

def connect():
    return sqlite3.connect(DB)

def setup():
    with connect() as con:
        con.execute("""
            CREATE TABLE IF NOT EXISTS books (
                book_id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                author TEXT NOT NULL,
                available INTEGER NOT NULL DEFAULT 1
            )
        """)

def add_book():
    title = input("Book title: ").strip()
    author = input("Author: ").strip()
    if not title or not author:
        print("Title and author are required.")
        return
    with connect() as con:
        con.execute("INSERT INTO books(title, author) VALUES (?, ?)", (title, author))
    print("Book added.")

def list_books():
    with connect() as con:
        rows = con.execute("SELECT book_id, title, author, available FROM books ORDER BY book_id").fetchall()
    if not rows:
        print("No books found.")
    for book_id, title, author, available in rows:
        status = "Available" if available else "Issued"
        print(f"{book_id}. {title} — {author} [{status}]")

def search_book():
    term = input("Search title or author: ").strip()
    with connect() as con:
        rows = con.execute(
            "SELECT book_id, title, author, available FROM books WHERE title LIKE ? OR author LIKE ?",
            (f"%{term}%", f"%{term}%")
        ).fetchall()
    for book_id, title, author, available in rows:
        print(f"{book_id}. {title} — {author} [{'Available' if available else 'Issued'}]")
    if not rows:
        print("No matching books.")

def update_status(available):
    try:
        book_id = int(input("Book ID: "))
    except ValueError:
        print("Enter a numeric book ID.")
        return
    with connect() as con:
        cur = con.execute("UPDATE books SET available=? WHERE book_id=?", (available, book_id))
        if cur.rowcount:
            print("Book status updated.")
        else:
            print("Book ID not found.")

def main():
    setup()
    while True:
        print("\n=== Library Management System ===")
        print("1. Add book\n2. View books\n3. Search books\n4. Issue book\n5. Return book\n6. Exit")
        choice = input("Choose: ").strip()
        if choice == "1":
            add_book()
        elif choice == "2":
            list_books()
        elif choice == "3":
            search_book()
        elif choice == "4":
            update_status(0)
        elif choice == "5":
            update_status(1)
        elif choice == "6":
            break
        else:
            print("Choose a valid option.")

if __name__ == "__main__":
    main()
