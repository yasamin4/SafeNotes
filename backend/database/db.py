import sqlite3
import os
from flask import g

# Define where your database file lives
DATABASE = "backend/database/database.db"

# Make sure the folder exists
os.makedirs(os.path.dirname(DATABASE), exist_ok=True)

# Initialize database schema (run this once to create tables)
def init_db():
    conn = sqlite3.connect(DATABASE)
    c = conn.cursor()

    # Create 'users' table
    c.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
    ''')

    # Create 'notes' table
    c.execute('''
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            content TEXT NOT NULL,
            user_id INTEGER NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    ''')
    conn.commit()
    conn.close()

# Connect to the DB and attach to Flask's g
def get_db():
    if 'db' not in g:
        g.db = sqlite3.connect(DATABASE)
        g.db.row_factory = sqlite3.Row
    return g.db
# Close DB connection at the end of request
def close_db(e=None):
    db = g.pop('db', None)
    if db is not None:
        db.close()
# This lets you run the file directly to create DB
if __name__ == '__main__':
    init_db()
    print("Database initialized successfully.")