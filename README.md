# 🎓 Student Management System

A menu-driven, command-line application for managing student records, written in pure Python. It supports adding, viewing, searching and deleting students, and includes a production-style **logging setup** that separates debug history from errors.

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/dependencies-none-brightgreen)
![Interface](https://img.shields.io/badge/interface-CLI-lightgrey)

---

## 📌 Table of Contents

- [Features](#-features)
- [Demo](#-demo)
- [Project Structure](#-project-structure)
- [Getting Started](#-getting-started)
- [Usage](#-usage)
- [Logging](#-logging)
- [How It Works](#-how-it-works)
- [Known Limitations](#-known-limitations)
- [Roadmap](#-roadmap)
- [Contributing](#-contributing)
- [License](#-license)

---

## ✨ Features

- **Add students** with name, age and class. A unique roll number is auto-generated.
- **View all students** in a single list.
- **Search a student** by roll number.
- **Delete a student** by roll number.
- **Input validation**: non-numeric ages and roll numbers are rejected with friendly messages instead of crashing.
- **Structured logging** to files and the console, with separate log levels.
- **Modular design**: each operation lives in its own class and file.
- **Zero dependencies**: only the Python standard library is used.

---

## 🎬 Demo

```text
===== WELCOME TO STUDENT MANAGEMENT SYSTEM =====

========== STUDENT MENU ==========
1. Add Student
2. View All Students
3. Search Student
4. Delete Student
5. Exit
Enter your choice: 1
Enter student name: Asha
Enter student age: 15
Enter student class: 10-A
Student successfully joined our school. Roll number is 1

Enter your choice: 3
Enter student roll number: 1

Student found:
{'name': 'Asha', 'age': 15, 'class': '10-A', 'Roll_number': 1}
```

---

## 📁 Project Structure

```text
student-management-system/
├── main.py                 # Entry point: menu loop and user input
├── logging_config.py       # Logger setup (file + console handlers)
├── students/
│   ├── __init__.py         # Makes `students` a Python package
│   ├── add_student.py      # Add_Student class + in-memory storage
│   ├── view_student.py     # View_Student class
│   ├── search_student.py   # Search_Student class
│   └── delete_student.py   # Delete_Student class
└── logs/                   # Created automatically on first run
    ├── application.log     # All messages (DEBUG and above)
    └── error.log           # Errors only
```

> **Note:** `add_student.py`, `view_student.py`, `search_student.py`, `delete_student.py` and `__init__.py` must sit inside a folder named `students/`, because `main.py` imports them as `students.add_student`, etc.

---

## 🚀 Getting Started

### Prerequisites

- Python **3.8 or newer**

Check your version:

```bash
python --version
```

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/<your-username>/student-management-system.git

# 2. Move into the project folder
cd student-management-system
```

No `pip install` is needed.

### Run the application

```bash
python main.py
```

---

## 🧭 Usage

| Option | Action | What it asks for |
|:------:|--------|------------------|
| `1` | Add Student | Name, age (number), class |
| `2` | View All Students | Nothing |
| `3` | Search Student | Roll number |
| `4` | Delete Student | Roll number |
| `5` | Exit | Nothing |

Each student record is stored as a dictionary:

```python
{"name": "Asha", "age": 15, "class": "10-A", "Roll_number": 1}
```

Roll numbers start at `1` and increase by one for every student added. They are never reused within a session.

---

## 📝 Logging

Logging is configured once in `logging_config.py` and shared by every module through the `student_management` logger hierarchy.

| Destination | Minimum level | Purpose |
|-------------|:-------------:|---------|
| `logs/application.log` | `DEBUG` | Full activity history |
| `logs/error.log` | `ERROR` | Errors only, for quick troubleshooting |
| Console | `WARNING` | Keeps the terminal clean for users |

**Log format (files):**

```text
27-11-2026 14:32:05 - student_management.students.add_student - INFO - Student named: Asha is added ! roll number is: 1.
```

**Design choices:**
- Child loggers (for example `student_management.students.add_student`) inherit the parent's handlers, so each module only needs `logging.getLogger(...)`.
- `propagate = False` prevents duplicate messages from reaching the root logger.
- An early-return guard stops handlers being added twice if `setup_logging()` is called again.
- Files use UTF-8 encoding.

---

## ⚙️ How It Works

1. `main.py` calls `setup_logging()` and starts an infinite menu loop.
2. User input is validated (for example, age must be an integer).
3. Each menu option creates an object from the matching class in `students/` and calls its method.
4. All records live in a shared dictionary `students` (defined in `add_student.py`), keyed by roll number.
5. `View_Student` returns **copies** of the records, so callers cannot accidentally modify stored data.

---

## ⚠️ Known Limitations

- **No persistence.** Data is stored in memory only, so all records are lost when the program exits.
- **No input validation for names or classes.** Empty values are accepted.
- **Single user, single session.** There is no database or concurrency handling.

---

## 🗺️ Roadmap

- [ ] Save and load records from JSON or CSV
- [ ] Migrate storage to SQLite
- [ ] Add an **Update Student** option
- [ ] Validate names, ages (sensible range) and classes
- [ ] Add unit tests with `pytest`
- [ ] Rename classes to PEP 8 style (`AddStudent`, `DeleteStudent`, ...)
- [ ] Optional GUI or web interface (Tkinter / Flask)

---

## 🤝 Contributing

Contributions are welcome.

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/your-feature`
3. Commit your changes: `git commit -m "Add your feature"`
4. Push the branch: `git push origin feature/your-feature`
5. Open a Pull Request

---

## 📄 License

This project is licensed under the **MIT License**. Add a `LICENSE` file to the repository to make it official.

---

## 👤 Author

**Your Name**
GitHub: [@your-username](https://github.com/your-username)

⭐ If you found this project useful, consider giving it a star!
