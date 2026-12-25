"""
Day 39 - Databases with SQLite
You will learn: tables, inserting, querying, joining, transactions.
"""

import sqlite3

# ":memory:" is a temporary database. Use a file name to keep the data.
db = sqlite3.connect(":memory:")
db.row_factory = sqlite3.Row           # access columns by name
db.execute("PRAGMA foreign_keys = ON")

db.executescript("""
    CREATE TABLE authors (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL UNIQUE
    );
    CREATE TABLE books (
        id INTEGER PRIMARY KEY,
        title TEXT NOT NULL,
        year INTEGER,
        author_id INTEGER NOT NULL REFERENCES authors(id)
    );
""")

# "with db" saves everything if the block succeeds, or undoes it if not.
with db:
    db.executemany("INSERT INTO authors (name) VALUES (?)",
                   [("George Orwell",), ("Jane Austen",)])
    db.executemany(
        "INSERT INTO books (title, year, author_id) VALUES (?, ?, ?)",
        [("1984", 1949, 1), ("Animal Farm", 1945, 1), ("Emma", 1815, 2)],
    )

# ALWAYS pass values with ?. Building SQL with f-strings lets an attacker
# run their own commands (SQL injection).
for row in db.execute("SELECT title, year FROM books WHERE year > ? ORDER BY year",
                      (1900,)):
    print(row["title"], row["year"])

# JOIN combines tables, GROUP BY summarises.
query = """
    SELECT authors.name, COUNT(*) AS total, MIN(books.year) AS first
    FROM books JOIN authors ON authors.id = books.author_id
    GROUP BY authors.id
    ORDER BY total DESC
"""
for row in db.execute(query):
    print(f"{row['name']}: {row['total']} book(s), first in {row['first']}")

try:
    with db:
        db.execute("UPDATE books SET year = 0")
        db.execute("INSERT INTO authors (name) VALUES ('Jane Austen')")
except sqlite3.IntegrityError as error:
    print("Undone:", error)
print(db.execute("SELECT MIN(year) FROM books").fetchone()[0])   # still 1815

db.close()

# YOUR TURN
# 1. Add a genre column and query all books of one genre.
# 2. UPDATE one book's year and DELETE another.
# 3. Store the gradebook from day 16 in a database.
