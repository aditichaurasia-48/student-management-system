# Database file for Student Management System
# Handles all database operations using SQLite

import sqlite3

# Connect to SQLite database (creates file if not exists)
conn = sqlite3.connect("students.db")
cursor = conn.cursor()

# Create students table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    age INTEGER
)
""")

conn.commit()

# Add new student to database
def add_student(name, age):
    cursor.execute(
        "INSERT INTO students (name, age) VALUES (?, ?)",
        (name, age)
    )
    conn.commit()

# Fetch all student records
def view_students():
    cursor.execute("SELECT * FROM students")
    return cursor.fetchall()

# Update student age using ID
def update_student(student_id, new_age):
    cursor.execute(
        "UPDATE students SET age = ? WHERE id = ?",
        (new_age, student_id)
    )
    conn.commit()

# Delete student using ID
def delete_student(student_id):
    cursor.execute(
        "DELETE FROM students WHERE id = ?",
        (student_id,)
    )
    conn.commit()
