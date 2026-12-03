
def create_student(connection, student):
    cursor = connection.execute(
        "INSERT INTO students (name, department, marks) VALUES (?, ?, ?)",
        (student.name, student.department, student.marks)
    )
    connection.commit()

    return get_student(connection, cursor.lastrowid)


def get_all_students(connection):
    cursor = connection.execute("SELECT * FROM students")
    return [dict(row) for row in cursor.fetchall()]


def get_student(connection, student_id):
    cursor = connection.execute(
        "SELECT * FROM students WHERE id = ?",
        (student_id,)
    )
    row = cursor.fetchone()

    return dict(row) if row else None


def update_student(connection, student_id, student):
    connection.execute(
        """
        UPDATE students
        SET name = ?, department = ?, marks = ?
        WHERE id = ?
        """,
        (student.name, student.department, student.marks, student_id)
    )
    connection.commit()

    return get_student(connection, student_id)


def delete_student(connection, student_id):
    cursor = connection.execute(
        "DELETE FROM students WHERE id = ?",
        (student_id,)
    )
    connection.commit()

    return cursor.rowcount > 0


def save_message(connection, message, reply):
    cursor = connection.execute(
        "INSERT INTO messages (message, reply) VALUES (?, ?)",
        (message, reply)
    )
    connection.commit()

    row = connection.execute(
        "SELECT * FROM messages WHERE id = ?",
        (cursor.lastrowid,)
    ).fetchone()

    return dict(row)


def get_all_messages(connection):
    cursor = connection.execute("SELECT * FROM messages")
    return [dict(row) for row in cursor.fetchall()]
