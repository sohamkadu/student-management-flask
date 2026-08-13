import sqlite3


def get_connection():
    conn = sqlite3.connect("students.db")
    conn.row_factory = sqlite3.Row
    return conn

def get_all_students():
    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    conn.close()

    return students

def add_student(name,age):
    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("INSERT INTO students (name,age) VALUES(?, ?)",
                   (name,age)
    )
    conn.commit()
    conn.close()

def get_student_by_id(id):
    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students WHERE id = ?",
                   (id,)
                   )

    student = cursor.fetchone()

    conn.close()

    return student

def update_student(id, name, age):
    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(" UPDATE students SET name = ?, age = ? WHERE id = ? ",
    (name,age,id)
)
    conn.commit()
    conn.close()

def delete_student(id):
    conn =get_connection()

    cursor = conn.cursor()

    cursor.execute("DELETE FROM students WHERE id = ?",
                   (id,)
    )

    conn.commit()
    conn.close()