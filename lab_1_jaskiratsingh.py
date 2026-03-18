import csv
import time

# ==============================
# Encryption Functions
# ==============================
def encrypt_password(password):
    return "".join(chr(ord(c) + 3) for c in password)

def decrypt_password(password):
    return "".join(chr(ord(c) - 3) for c in password)

# ==============================
# Classes
# ==============================
class Student:
    def __init__(self, email, first, last, course, grade, marks):
        self.email = email
        self.first = first
        self.last = last
        self.course = course
        self.grade = grade
        self.marks = int(marks)

class Professor:
    def __init__(self, email, name, rank, course_id):
        self.email = email
        self.name = name
        self.rank = rank
        self.course_id = course_id

class LoginUser:
    def __init__(self, email, password, role):
        self.email = email
        self.password = password
        self.role = role

# ==============================
# Data Storage
# ==============================
students = []
professors = []
users = []

# ==============================
# STUDENT CSV
# ==============================
def load_students():
    try:
        with open("students.csv", "r") as f:
            reader = csv.reader(f)
            next(reader)
            for row in reader:
                students.append(Student(*row))
    except:
        pass

def save_students():
    with open("students.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["email","first","last","course","grade","marks"])
        for s in students:
            writer.writerow([s.email, s.first, s.last, s.course, s.grade, s.marks])

# ==============================
# PROFESSOR CSV
# ==============================
def load_professors():
    try:
        with open("professors.csv", "r") as f:
            reader = csv.reader(f)
            next(reader)
            for row in reader:
                professors.append(Professor(*row))
    except:
        pass

def save_professors():
    with open("professors.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["email","name","rank","course_id"])
        for p in professors:
            writer.writerow([p.email, p.name, p.rank, p.course_id])

def add_professor():
    email = input("Email: ")
    name = input("Name: ")
    rank = input("Rank: ")
    course = input("Course ID: ")

    professors.append(Professor(email, name, rank, course))
    save_professors()
    print("✅ Professor added!")

def display_professors():
    for p in professors:
        print(p.email, p.name, p.rank, p.course_id)

def delete_professor():
    email = input("Enter email to delete: ")
    global professors
    professors = [p for p in professors if p.email != email]
    save_professors()
    print("Deleted!")

# ==============================
# LOGIN CSV
# ==============================
def load_users():
    try:
        with open("login.csv", "r") as f:
            reader = csv.reader(f)
            next(reader)
            for row in reader:
                users.append(LoginUser(*row))
    except:
        pass

def save_users():
    with open("login.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["email","password","role"])
        for u in users:
            writer.writerow([u.email, u.password, u.role])

def register():
    email = input("Email: ")
    password = input("Password: ")
    role = input("Role (student/professor): ")

    enc = encrypt_password(password)
    users.append(LoginUser(email, enc, role))
    save_users()

    print("✅ Registered successfully!")

def login():
    email = input("Email: ")
    password = input("Password: ")

    for u in users:
        if u.email == email:
            if decrypt_password(u.password) == password:
                print(f"✅ Login successful as {u.role}")
                return True
    print("❌ Login failed")
    return False

# ==============================
# STUDENT FUNCTIONS
# ==============================
def add_student():
    email = input("Email: ")
    first = input("First Name: ")
    last = input("Last Name: ")
    course = input("Course: ")
    grade = input("Grade: ")
    marks = input("Marks: ")

    students.append(Student(email, first, last, course, grade, marks))
    save_students()
    print("✅ Student added!")

def display_students():
    for s in students:
        print(s.email, s.first, s.last, s.course, s.grade, s.marks)

def delete_student():
    email = input("Enter email: ")
    global students
    students = [s for s in students if s.email != email]
    save_students()
    print("Deleted!")

def search_student():
    email = input("Enter email: ")
    start = time.time()

    for s in students:
        if s.email == email:
            print("Found:", s.first, s.last, s.marks)

    end = time.time()
    print("Search Time:", end - start)

def sort_students():
    students.sort(key=lambda x: x.marks)
    print("Sorted!")

def average_marks():
    if len(students) == 0:
        return
    avg = sum(s.marks for s in students) / len(students)
    print("Average:", avg)

def median_marks():
    marks = sorted([s.marks for s in students])
    n = len(marks)
    if n == 0:
        return
    if n % 2 == 0:
        median = (marks[n//2] + marks[n//2 - 1]) / 2
    else:
        median = marks[n//2]
    print("Median:", median)

# ==============================
# MAIN MENU
# ==============================
def menu():
    load_students()
    load_professors()
    load_users()

    while True:
        print("\n===== CheckMyGrade =====")
        print("1. Register")
        print("2. Login")
        print("3. Add Student")
        print("4. Display Students")
        print("5. Search Student")
        print("6. Sort Students")
        print("7. Average Marks")
        print("8. Median Marks")
        print("9. Add Professor")
        print("10. Display Professors")
        print("11. Delete Professor")
        print("12. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            register()
        elif choice == "2":
            login()
        elif choice == "3":
            add_student()
        elif choice == "4":
            display_students()
        elif choice == "5":
            search_student()
        elif choice == "6":
            sort_students()
        elif choice == "7":
            average_marks()
        elif choice == "8":
            median_marks()
        elif choice == "9":
            add_professor()
        elif choice == "10":
            display_professors()
        elif choice == "11":
            delete_professor()
        elif choice == "12":
            break
        else:
            print("Invalid choice!")

menu()