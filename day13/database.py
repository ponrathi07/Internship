
import sqlite3
from pathlib import Path


# Reuse the existing Day 7 database
DATABASE_PATH = (
    Path(__file__).resolve().parent.parent
    / "day7"
    / "students.db"
)


def get_connection():
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    return connection


# Create chat history table
def init_db():
    connection = get_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS chat_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            session_id TEXT NOT NULL,
            role TEXT NOT NULL,
            content TEXT NOT NULL,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()


# Save user or assistant message
def save_message(session_id, role, content):
    connection = get_connection()

    connection.execute(
        """
        INSERT INTO chat_history (session_id, role, content)
        VALUES (?, ?, ?)
        """,
        (session_id, role, content)
    )

    connection.commit()
    connection.close()


# Get the latest 10 messages in chronological order
def get_recent_history(session_id):
    connection = get_connection()

    cursor = connection.execute(
        """
        SELECT role, content
        FROM chat_history
        WHERE session_id = ?
        ORDER BY id DESC
        LIMIT 10
        """,
        (session_id,)
    )

    messages = [dict(row) for row in cursor.fetchall()]

    connection.close()

    return list(reversed(messages))
