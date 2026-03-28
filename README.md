# ✅ Todo Task Manager

A web-based task management app built with **Python Flask** and **SQLite**. Runs in the browser with a clean, responsive UI.

Built by **Kimani Mukundi** as part of a personal Python & web development portfolio.

---

## ✨ Features

- Add tasks with title, description, priority and due date
- Mark tasks as complete / undo completion
- Edit and delete tasks
- Filter by All / Active / Completed
- Task stats dashboard (total, active, completed, % done)
- Colour-coded priorities (High 🔴, Medium 🟡, Low 🟢)
- Data persisted in SQLite database

---

## 🛠️ Tech Stack

- **Python 3 + Flask** — web framework
- **SQLite3** — database (built-in, no server needed)
- **HTML + CSS** — frontend UI
- **Jinja2** — Flask's templating engine

---

## 🚀 How to Run

### 1. Clone the repo
```bash
git clone https://github.com/kyatrixxkush/todo-app.git
cd todo-app
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the app
```bash
python app.py
```

### 4. Open in browser
Go to: **http://127.0.0.1:5000**

---

## 📁 Project Structure

```
todo-app/
├── app.py               # Flask app and routes
├── tasks.db             # SQLite database (auto-created)
├── requirements.txt     # Dependencies
├── templates/
│   ├── index.html       # Main task list page
│   └── edit.html        # Edit task page
└── README.md
```

---

## 💡 Key Concepts Demonstrated

- Flask routing and HTTP methods (GET, POST)
- SQLite database with CRUD operations
- Jinja2 templating (loops, conditionals, variables)
- Web forms and user input handling
- Responsive UI with pure CSS
- MVC-style separation (routes / database / templates)
