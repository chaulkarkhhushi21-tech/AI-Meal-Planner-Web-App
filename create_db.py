import sqlite3

# Create (or open) the database file
conn = sqlite3.connect("users.db")

# Create the users table
conn.execute("""
CREATE TABLE IF NOT EXISTS users(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT,
    password TEXT
)
""")

# Insert a test user so you can log in
conn.execute("""
INSERT INTO users (name, email, password)
VALUES (?, ?, ?)
""", ("Test User", "test@example.com", "1234"))

conn.commit()
conn.close()