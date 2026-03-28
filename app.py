"""
app.py - Todo Task Manager
Author: Kimani Mukundi
Description: A Flask web app to manage tasks with priorities, due dates and completion tracking.
"""

from flask import Flask, render_template, request, redirect, url_for
import sqlite3
import os
from datetime import datetime

app = Flask(__name__)
DB_FILE = "tasks.db"


# ─────────────────────────────────────────────
# DATABASE
# ─────────────────────────────────────────────

def get_db():
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            title       TEXT NOT NULL,
            description TEXT,
            priority    TEXT DEFAULT 'Medium',
            due_date    TEXT,
            completed   INTEGER DEFAULT 0,
            created_at  TEXT DEFAULT (datetime('now'))
        )
    """)
    conn.commit()
    conn.close()


# ─────────────────────────────────────────────
# ROUTES
# ─────────────────────────────────────────────

@app.route("/")
def index():
    filter_by = request.args.get("filter", "all")
    conn = get_db()

    if filter_by == "active":
        tasks = conn.execute("SELECT * FROM tasks WHERE completed = 0 ORDER BY due_date ASC, priority DESC").fetchall()
    elif filter_by == "completed":
        tasks = conn.execute("SELECT * FROM tasks WHERE completed = 1 ORDER BY created_at DESC").fetchall()
    else:
        tasks = conn.execute("SELECT * FROM tasks ORDER BY completed ASC, due_date ASC").fetchall()

    total     = conn.execute("SELECT COUNT(*) FROM tasks").fetchone()[0]
    completed = conn.execute("SELECT COUNT(*) FROM tasks WHERE completed = 1").fetchone()[0]
    conn.close()

    return render_template("index.html", tasks=tasks, filter_by=filter_by,
                           total=total, completed=completed)


@app.route("/add", methods=["POST"])
def add_task():
    title       = request.form.get("title", "").strip()
    description = request.form.get("description", "").strip()
    priority    = request.form.get("priority", "Medium")
    due_date    = request.form.get("due_date", "")

    if title:
        conn = get_db()
        conn.execute("""
            INSERT INTO tasks (title, description, priority, due_date)
            VALUES (?, ?, ?, ?)
        """, (title, description, priority, due_date or None))
        conn.commit()
        conn.close()

    return redirect(url_for("index"))


@app.route("/complete/<int:task_id>")
def complete_task(task_id):
    conn = get_db()
    task = conn.execute("SELECT completed FROM tasks WHERE id = ?", (task_id,)).fetchone()
    if task:
        new_status = 0 if task["completed"] else 1
        conn.execute("UPDATE tasks SET completed = ? WHERE id = ?", (new_status, task_id))
        conn.commit()
    conn.close()
    return redirect(request.referrer or url_for("index"))


@app.route("/delete/<int:task_id>")
def delete_task(task_id):
    conn = get_db()
    conn.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
    conn.commit()
    conn.close()
    return redirect(request.referrer or url_for("index"))


@app.route("/edit/<int:task_id>", methods=["GET", "POST"])
def edit_task(task_id):
    conn = get_db()
    if request.method == "POST":
        title       = request.form.get("title", "").strip()
        description = request.form.get("description", "").strip()
        priority    = request.form.get("priority", "Medium")
        due_date    = request.form.get("due_date", "")
        conn.execute("""
            UPDATE tasks SET title=?, description=?, priority=?, due_date=?
            WHERE id=?
        """, (title, description, priority, due_date or None, task_id))
        conn.commit()
        conn.close()
        return redirect(url_for("index"))

    task = conn.execute("SELECT * FROM tasks WHERE id = ?", (task_id,)).fetchone()
    conn.close()
    return render_template("edit.html", task=task)


# ─────────────────────────────────────────────
# RUN
# ─────────────────────────────────────────────

if __name__ == "__main__":
    init_db()
    print("✅ Todo App running → http://127.0.0.1:5000")
    app.run(debug=True)
