from flask import Flask, request,render_template,redirect,url_for, flash
from database import (
    get_connection, 
    get_all_students,
    add_student,
    get_student_by_id, 
    update_student, 
    delete_student
)
# print(dir(Flask))

app = Flask(__name__)

app.secret_key = "my-secret-key"


def create_table():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS students(
        id INTEGER PRIMARY KEY,
        name TEXT,
        age INTEGER
    )
    """)

    conn.commit()
    conn.close()



@app.route("/",methods=['GET','POST'])
def add():

    if request.method == "GET":
        return render_template("form.html")

    if request.method == "POST":
        name = request.form["name"]
        age = request.form["age"]
        

        conn = get_connection()
        cursor = conn.cursor()

        
        add_student(name,age)

        flash("student added succesfully")

        return redirect(url_for("show"))

@app.route("/show",methods=['GET','POST'])
def show():
  
    students = get_all_students()
    return render_template("table.html", students = students)


@app.route('/edit/<int:id>',methods=['GET','POST'])
def edit_student(id):
    

    if request.method == "GET":
        student = get_student_by_id(id)

        return render_template("edit.html",student=student)
    
    if request.method == "POST":
        name = request.form["updated_name"]
        age = request.form["updated_age"]

        update_student(id, name, age)

        flash("student updated sucessfully")

        return redirect(url_for("show"))
    
@app.route('/delete/<int:id>')
def remove_student(id):

    if request.method == "GET":
        delete_student(id)

        flash("student removed rucessfully")
        return redirect(url_for("show"))

create_table()

if __name__ == "__main__":
    app.run(debug=True)