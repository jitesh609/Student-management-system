import sqlite3

# Database connect
conn = sqlite3.connect("students.db")
cursor = conn.cursor()

# Table create
cursor.execute("""
CREATE TABLE IF NOT EXISTS students(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    age INTEGER,
    course TEXT
)
""")

conn.commit()


def add_student():
    name = input("Enter Name: ")
    age = input("Enter Age: ")
    course = input("Enter Course: ")

    cursor.execute(
        "INSERT INTO students (name, age, course) VALUES (?, ?, ?)",
        (name, age, course)
    )

    conn.commit()
    print("Student Added Successfully")


def view_students():
    cursor.execute("SELECT * FROM students")
    rows = cursor.fetchall()

    print("\nStudent Records")
    print("----------------")

    for row in rows:
        print("ID:", row[0], "| Name:", row[1], "| Age:", row[2], "| Course:", row[3])


def update_student():
    student_id = input("Enter ID to Update: ")
    name = input("Enter New Name: ")
    age = input("Enter New Age: ")
    course = input("Enter New Course: ")

    cursor.execute(
        "UPDATE students SET name=?, age=?, course=? WHERE id=?",
        (name, age, course, student_id)
    )

    conn.commit()
    print("Student Updated Successfully")


def delete_student():
    student_id = input("Enter ID to Delete: ")

    cursor.execute(
        "DELETE FROM students WHERE id=?",
        (student_id,)
    )

    conn.commit()
    print("Student Deleted Successfully")


while True:

    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        update_student()

    elif choice == "4":
        delete_student()

    elif choice == "5":
        print("Goodbye")
        break

    else:
        print("Invalid Choice")

conn.close()