# Student Marks Manager

A Python-based command-line application for managing student records and calculating academic results.

## Features

- Add student records (name, age and marks)
- Search students by name (case-insensitive)
- View all registered students
- Calculate average marks
- Find the highest scorer (topper)
- Input validation for names, ages and marks
- Prevent duplicate student records
- Save and load student records using JSON
- Menu-driven interface
- Modular code structure

## Tech Stack

- **Language:** Python
- **Data Storage:** JSON

## Project Structure

```text
Student-Marks-Manager/
├── main.py
├── menu.py
├── students.py
├── storage.py
├── .gitignore
└── README.md
```

| File | Responsibility |
|---|---|
| `main.py` | Application entry point |
| `menu.py` | Displays and handles the main menu |
| `students.py` | Handles student operations and validation |
| `storage.py` | Handles JSON data storage |
| `.gitignore` | Specifies files Git should ignore |

## Installation & Setup

1. Make sure Python is installed.
2. Clone this repository:

```bash
git clone https://github.com/sreehari-sathish-dev/Student-Marks-Manager.git
```

3. Open the project folder:

```bash
cd Student-Marks-Manager
```

## How to Run

```bash
python main.py
```

## Project Status

**Beta 2** — Core functionality, JSON persistence and input validation are implemented. More features are in development.

## Future Improvements

- Edit student records
- Delete student records
- Improve error handling
- Develop a graphical user interface (GUI)

---

*Built as part of my journey to becoming a software developer.*

