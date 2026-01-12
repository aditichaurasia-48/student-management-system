# Student Management System
# This file handles the menu and user interaction

from database import *

# Program starts here
print("Welcome to Student Management System")

# Menu runs continuously until user chooses Exit
while True:
    print("\n1. Add Student")
    print("2. View Students")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Exit")

    # Taking user choice
    choice = input("Enter choice: ")

    # Add student
    if choice == "1":
        name = input("Enter name: ")
        age = int(input("Enter age: "))
        add_student(name, age)
        print("Student added successfully")

    # View all students
    elif choice == "2":
        students = view_students()
        for s in students:
            print(s)

    # Update student details
    elif choice == "3":
        sid = int(input("Enter student ID: "))
        new_age = int(input("Enter new age: "))
        update_student(sid, new_age)
        print("Student updated successfully")

    # Delete student record
    elif choice == "4":
        sid = int(input("Enter student ID: "))
        delete_student(sid)
        print("Student deleted successfully")

    # Exit program
    elif choice == "5":
        print("Exiting the program...")
        break

    # Invalid choice handling
    else:
        print("Invalid choice. Please try again.")
