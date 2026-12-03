from flask import Flask, request,render_template,redirect,url_for, flash, session
from werkzeug.security import generate_password_hash, check_password_hash
from functools import wraps
from database import (
    get_connection, 
    get_all_students,
    add_student,
    get_student_by_id, 
    update_student, 
    delete_student,
    create_users_table,
    add_register_user,
    get_user_by_username,
    get_user_by_id,
    create_table,
    add_user_id_column
)
import sqlite3

app = Flask(__name__)

app.secret_key = "my-secret-key"



def login_required(function):

    @wraps(function)
    def wrapper(*args,**kwargs):

        if session.get("user_id") is None:
            return redirect(url_for('login'))

        return function(*args,**kwargs)

    return wrapper

@app.route("/",methods=['GET','POST'])
@login_required
def add():

    if request.method == "GET":
        return render_template("form.html")

    if request.method == "POST":
        name = request.form["name"]
        age = request.form["age"]
        

        conn = get_connection()
        cursor = conn.cursor()

        user_id = session.get("user_id")

        add_student(name,age,user_id)

        flash("student added succesfully")

        return redirect(url_for("show"))

@app.route("/show",methods=['GET','POST'])
@login_required
def show():
   
        
        user_id = session.get("user_id")
    
        students = get_all_students(user_id)
        return render_template("table.html", students = students)
    
    


@app.route('/edit/<int:id>',methods=['GET','POST'])
@login_required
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
@login_required
def remove_student(id):

    if request.method == "GET":
        delete_student(id)

        flash("student removed rucessfully")
        return redirect(url_for("show"))

@app.route('/register', methods = ['POST','GET'])
def register():

    if request.method == "GET":
        return render_template("register.html")

    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]


        password_hash = generate_password_hash(password)

        try:
            add_register_user(username,password_hash)

        except sqlite3.IntegrityError:
            flash("Username already existed")
            return redirect(url_for('login'))

        flash("Registration successfull!")

        return redirect(url_for('login'))

@app.route('/login', methods=['GET','POST'])
def login():
    if request.method == "GET":
        return render_template("login.html")

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        user = get_user_by_username(username)

        if user is None: 
            flash("invalid username or password")
            return redirect(url_for('login'))
        
        if check_password_hash(user["password_hash"],password):

            session["user_id"] = user["id"]

            return redirect(url_for('profile'))
        
        else:
            flash("Invalid username or password")
            return redirect(url_for('login'))

#Checking for user_id 
@app.route('/profile')
def profile():

    user_id = session.get("user_id")

    if user_id is None:
        return redirect(url_for('login'))

    user = get_user_by_id(user_id)
    return render_template('profile.html',user = user)

#logout 
@app.route('/logout')
def logout():

    session.clear()

    flash("You have been logged out")

    return redirect(url_for('login'))

create_users_table()

create_table()







if __name__ == "__main__":
    app.run(debug=True)