"""Initialize the SQLite database for the Contact Form Website.

This script creates a simple `messages` table used by `app.py`.
Run: python init_db.py
"""
import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "messages.db")


def init_db(path=DB_PATH):
    """Create the database and messages table if they do not exist."""
    conn = sqlite3.connect(path)
    cur = conn.cursor()
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            subject TEXT NOT NULL,
            message TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
        """
    )
    conn.commit()
    conn.close()
    print(f"Initialized database at: {path}")


if __name__ == "__main__":
    init_db()
