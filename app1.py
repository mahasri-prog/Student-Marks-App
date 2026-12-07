import sqlite3

conn = sqlite3.connect("students.db")
cur = conn.cursor()
cur.execute("CREATE TABLE IF NOT EXISTS students (name TEXT, marks INTEGER)")

while True:
    print("\n1. Add Student  2. View All  3. Exit")
    choice = input("Choose: ")

    if choice == "1":
        name = input("Name: ")
        marks = int(input("Marks: "))
        cur.execute("INSERT INTO students VALUES (?,?)", (name, marks))
        conn.commit()
        print("Student Added!")

    elif choice == "2":
        for row in cur.execute("SELECT * FROM students"):
            print(row)

    elif choice == "3":
        break

conn.close()