from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

DATABASE = "student.db"


# Database Connection
def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


# Create Table
def create_table():
    conn = get_db_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS students(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER NOT NULL,
            gender TEXT NOT NULL,
            course TEXT NOT NULL,
            email TEXT NOT NULL,
            phone TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


create_table()


# Home Page + Search
@app.route("/")
def index():

    search = request.args.get("search")

    conn = get_db_connection()

    if search:
        students = conn.execute(
            "SELECT * FROM students WHERE name LIKE ?",
            ('%' + search + '%',)
        ).fetchall()
    else:
        students = conn.execute(
            "SELECT * FROM students"
        ).fetchall()

    conn.close()

    return render_template(
        "index.html",
        students=students
    )


# Add Student
@app.route("/add", methods=["GET", "POST"])
def add_student():

    if request.method == "POST":

        conn = get_db_connection()

        conn.execute(
            """
            INSERT INTO students
            (name, age, gender, course, email, phone)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                request.form["name"],
                request.form["age"],
                request.form["gender"],
                request.form["course"],
                request.form["email"],
                request.form["phone"]
            )
        )

        conn.commit()
        conn.close()

        return redirect(url_for("index"))

    return render_template("add_student.html")


# Edit Student
@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit_student(id):

    conn = get_db_connection()

    if request.method == "POST":

        conn.execute(
            """
            UPDATE students
            SET
                name=?,
                age=?,
                gender=?,
                course=?,
                email=?,
                phone=?
            WHERE id=?
            """,
            (
                request.form["name"],
                request.form["age"],
                request.form["gender"],
                request.form["course"],
                request.form["email"],
                request.form["phone"],
                id
            )
        )

        conn.commit()
        conn.close()

        return redirect(url_for("index"))

    student = conn.execute(
        "SELECT * FROM students WHERE id=?",
        (id,)
    ).fetchone()

    conn.close()

    return render_template(
        "edit_student.html",
        student=student
    )


# Delete Student
@app.route("/delete/<int:id>")
def delete_student(id):

    conn = get_db_connection()

    conn.execute(
        "DELETE FROM students WHERE id=?",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect(url_for("index"))


# Run Application
if __name__ == "__main__":
    app.run(debug=True)