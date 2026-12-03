
import sqlite3

DATABASE_NAME = "students.db"


def create_tables(database_name=DATABASE_NAME):
    connection = sqlite3.connect(database_name)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            department TEXT NOT NULL,
            marks REAL NOT NULL
        )
    """)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            message TEXT NOT NULL,
            reply TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()


def get_db():
    connection = sqlite3.connect(DATABASE_NAME)
    connection.row_factory = sqlite3.Row

    try:
        yield connection
    finally:
        connection.close()
