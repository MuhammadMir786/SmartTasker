from flask import Flask, render_template, request, redirect, url_for, session, flash, jsonify
from dotenv import load_dotenv
import os
import sqlite3
from werkzeug.security import generate_password_hash, check_password_hash
from functools import wraps

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY")

@app.route("/")
def index():
    username = None
    if "user_id" in session:
        conn = sqlite3.connect("database.db")
        cursor = conn.cursor()
        cursor.execute("SELECT username FROM users WHERE id = ?", (session["user_id"],))
        row = cursor.fetchone()
        conn.close()
        if row:
            username = row[0]
    return render_template("index.html", username=username)

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")
        confirmation = request.form.get("confirmation")

        errors = {}
        if not username:
            errors["username"] = "Username is required."
        if not password:
            errors["password"] = "Password is required."
        if not confirmation:
            errors["confirmation"] = "Please confirm your password."
        elif password != confirmation:
            errors["confirmation"] = "Passwords don't match."

        if errors:
            return render_template("register.html", errors=errors, username=username)

        conn = sqlite3.connect("database.db")
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users WHERE username = ?", (username,))
        if cursor.fetchone():
            conn.close()
            flash("Username already taken.")
            return redirect(url_for("register"))

        hashed_password = generate_password_hash(password)
        cursor.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, hashed_password))
        conn.commit()
        conn.close()

        return redirect(url_for("login"))

    return render_template("register.html", errors={}, username="")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        errors = {}
        if not username:
            errors["username"] = "Username is required."
        if not password:
            errors["password"] = "Password is required."

        if errors:
            return render_template("login.html", errors=errors, username=username)

        conn = sqlite3.connect("database.db")
        cursor = conn.cursor()
        cursor.execute("SELECT id, password FROM users WHERE username = ?", (username,))
        row = cursor.fetchone()
        conn.close()

        if row is None or not check_password_hash(row[1], password):
            flash("Invalid username or password.")
            return render_template("login.html", errors={}, username=username)

        session["user_id"] = row[0]
        return redirect(url_for("index"))

    return render_template("login.html", errors={}, username="")

@app.route("/logout", methods=["GET", "POST"])
def logout():
    session.clear()
    return redirect("/")

def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if "user_id" not in session:
            return redirect(url_for("login"))
        return f(*args, **kwargs)
    return decorated_function

@app.route("/tasks", methods=["GET", "POST"])
@login_required
def tasks():
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    if request.method == "POST":
        description = request.form["description"]
        priority = request.form.get("priority", "Medium")
        cursor.execute("INSERT INTO tasks (user_id, description, priority) VALUES (?, ?, ?)",
                       (session["user_id"], description, priority))
        conn.commit()

    cursor.execute("SELECT id, description, completed, pinned, priority FROM tasks WHERE user_id = ? ORDER BY pinned DESC, task_order ASC",
                   (session["user_id"],))
    tasks = cursor.fetchall()

    cursor.execute("SELECT COUNT(*) FROM tasks WHERE user_id = ? AND completed = 1", (session["user_id"],))
    completed_count = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM tasks WHERE user_id = ?", (session["user_id"],))
    total_count = cursor.fetchone()[0]

    conn.close()
    return render_template("tasks.html", tasks=tasks, completed_count=completed_count, total_count=total_count)

@app.route("/complete/<int:task_id>")
@login_required
def complete_task(task_id):
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()
    cursor.execute("UPDATE tasks SET completed = 1 WHERE id = ? AND user_id = ?", (task_id, session["user_id"]))
    conn.commit()
    conn.close()
    return redirect(url_for("tasks"))

@app.route("/delete/<int:task_id>")
@login_required
def delete_task(task_id):
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()
    cursor.execute("DELETE FROM tasks WHERE id = ? AND user_id = ?", (task_id, session["user_id"]))
    conn.commit()
    conn.close()
    return redirect(url_for("tasks"))

@app.route("/pin/<int:task_id>", methods=["POST"])
@login_required
def toggle_pin(task_id):
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()
    cursor.execute("SELECT pinned FROM tasks WHERE id = ? AND user_id = ?", (task_id, session["user_id"]))
    task = cursor.fetchone()
    if task:
        new_pinned = 0 if task[0] else 1
        cursor.execute("UPDATE tasks SET pinned = ? WHERE id = ?", (new_pinned, task_id))
        conn.commit()
    conn.close()
    return redirect(url_for("tasks"))

@app.route("/edit/<int:task_id>", methods=["POST"])
@login_required
def edit_task(task_id):
    new_description = request.form.get("description")
    if new_description:
        conn = sqlite3.connect("database.db")
        cursor = conn.cursor()
        cursor.execute("UPDATE tasks SET description = ? WHERE id = ? AND user_id = ?",
                       (new_description, task_id, session["user_id"]))
        conn.commit()
        conn.close()
    return redirect(url_for("tasks"))


@app.route("/assistant")
@login_required
def assistant():
    return render_template("assistant.html")


if __name__ == "__main__":
    app.run(debug=True)
