import sqlite3




def create_table():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS students(
        id INTEGER PRIMARY KEY,
        name TEXT,
        age INTEGER,
        user_id INTEGER
    )
    """)

    conn.commit()
    conn.close()



def create_users_table():
    conn = get_user_connection()
    cursor = conn.cursor()

    cursor.execute('''CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY, username TEXT UNIQUE NOT NULL, password_hash TEXT NOT NULL )
    ''')

    conn.commit()
    conn.close()

def get_connection():
    conn = sqlite3.connect("students.db")
    conn.row_factory = sqlite3.Row
    return conn

def get_user_connection():
    conn = sqlite3.connect("users.db")
    return conn

def get_all_students(user_id):
    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students WHERE user_id = ?",
                   (user_id,)
                )
    students = cursor.fetchall()

    conn.close()

    return students

def add_student(name,age,user_id):
    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("INSERT INTO students (name,age, user_id) VALUES(?, ?, ?)",
                   (name,age,user_id)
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

def add_register_user(username, password_hash):

    conn = get_user_connection()
    cursor = conn.cursor()

    cursor.execute("INSERT INTO users (username, password_hash) VALUES (?, ?)",
                    (username, password_hash)
            )
    
    
    conn.commit()
    conn.close()

def get_user_by_username(username):
    conn = get_user_connection()
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM users WHERE username = ?",
                   (username,)
        )

    user = cursor.fetchone()

    conn.close()

    return user

def get_user_by_id(id):
    conn = get_user_connection()
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM users WHERE id = ?",
                   (id,)
        )

    user = cursor.fetchone()

    conn.close()

    return user

def add_user_id_column():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("ALTER TABLE students ADD COLUMN user_id INTEGER")

    conn.commit()
    conn.close()



