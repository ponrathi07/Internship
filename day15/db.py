
import sqlite3
from pathlib import Path
from datetime import datetime, timezone

BASE_DIR = Path(__file__).resolve().parent
DATABASE_PATH = BASE_DIR / "studentai.db"


def get_connection():
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database():
    connection = get_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS chat_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            session_id TEXT NOT NULL,
            role TEXT NOT NULL,
            message TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()

    print("Database initialized successfully!")


def save_message(session_id, role, message):
    connection = get_connection()

    created_at = datetime.now(timezone.utc).isoformat()

    connection.execute(
        """
        INSERT INTO chat_history
        (session_id, role, message, created_at)
        VALUES (?, ?, ?, ?)
        """,
        (session_id, role, message, created_at)
    )

    connection.commit()
    connection.close()


def get_history(session_id):
    connection = get_connection()

    rows = connection.execute(
        """
        SELECT id, session_id, role, message, created_at
        FROM chat_history
        WHERE session_id = ?
        ORDER BY id ASC
        """,
        (session_id,)
    ).fetchall()

    connection.close()

    return [dict(row) for row in rows]


def clear_history(session_id):
    connection = get_connection()

    connection.execute(
        "DELETE FROM chat_history WHERE session_id = ?",
        (session_id,)
    )

    connection.commit()
    connection.close()
