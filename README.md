# Student Management System

A Flask-based Student Management System with user authentication and CRUD functionality for managing student records.

This project was built to practice Flask, SQLite, Jinja2, authentication, sessions, password hashing, CRUD operations, database organization, and Git/GitHub.

This project allows users to add, view, edit, and delete student records. It was built to practice Flask routing, forms, Jinja2 templates, SQLite database operations, CRUD functionality, and template inheritance.

## Features

- User registration
- User login and logout
- Password hashing using Werkzeug
- Session-based authentication
- Protected routes using a custom `login_required` decorator
- Add new students
- View all students
- Edit student details
- Delete student records
- Flash messages for user feedback
- SQLite database
- Jinja2 template inheritance
- Dynamic routes using student IDs
- Parameterized SQL queries
- Clean and responsive user interface

## Technologies Used

- Python
- Flask
- SQLite
- HTML
- CSS
- Jinja2
- Werkzeug
- Git
- GitHub

## How to Run

### 1. Clone the repository

```bash
git clone https://github.com/sohamkadu/student-management-flask.git
```

### 2. Open the project folder

```bash
cd student-management-flask
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

```bash
.venv\Scripts\activate
```

### 5. Install the required packages

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
python app.py
```

### 7. Open the application

Open your browser and go to:

```text
http://127.0.0.1:5000
```

## Screenshots

### Login

![Login](screenshots/login.png)

### Register

![Register](screenshots/register.png)

### Add Student

![Add Student](screenshots/add-student.png)

### Student List

![Student List](screenshots/student-list.png)

### Edit Student

![Edit Student](screenshots/edit-student.png)

## CRUD Operations

This project implements the basic CRUD operations:

- **Create** – Add a new student
- **Read** – View all students
- **Update** – Edit student information
- **Delete** – Delete a student

## What I Learned

While building this project, I learned how to:

- Create Flask routes
- Handle GET and POST requests
- Receive form data using `request.form`
- Work with SQLite databases
- Perform CRUD operations
- Use parameterized SQL queries
- Use `fetchone()` and `fetchall()`
- Use `sqlite3.Row`
- Create dynamic Flask routes
- Use Jinja2 template inheritance
- Use `redirect()` and `url_for()`
- Use Flask `flash()` messages
- Separate database functions from Flask routes
- Create reusable database connection functions
- Style Flask templates using CSS
- Use Git and GitHub for version control

## Author

**Soham Kadu**

GitHub: https://github.com/sohamkadu