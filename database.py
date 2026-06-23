import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILE_PATH = os.path.join(BASE_DIR, "students.json")

def load_data():
    global students_database
    try:
        with open(FILE_PATH, "r") as file:
            students_database = json.load(file)
            print("Data loaded successfully!")
    except FileNotFoundError:
        print("No previous data found.")
    except json.JSONDecodeError:
        print("Data file is corrupted. Starting with empty database.")

students_database = {}
def add_student(students_database, roll_number, name, grade):
    if roll_number in students_database:
        print("Roll number already exists.")
    else:
        students_database[roll_number] = {'name': name, 'grade': grade}
        save_data()

def search_student(students_database, roll_number):
    if roll_number in students_database:
        student = students_database[roll_number]
        print(f"Student found: Roll Number: {roll_number}, Name: {student['name']}, Grade: {student['grade']}")
    else:
        print("Student not found.")

def remove_student(students_database, roll_number):
    if roll_number in students_database:
        del students_database[roll_number]
        print(f"Student with Roll Number {roll_number} has been removed.")
        save_data()
    else:
        print("Student not found.")

def update_marks(students_database, roll_number, new_grade):
    if roll_number in students_database:
        students_database[roll_number]['grade'] = new_grade
        print(f"Student with Roll Number {roll_number} has been updated with new grade: {new_grade}.")
        save_data()
    else:
        print("Student not found.")

def show_topper(students_database):
    if not students_database:
        print("No students in the database.")
        return
    highest = max(student['grade']
              for student in students_database.values())
    for t in students_database:
        if students_database[t]['grade'] == highest:
            print(f"Topper: Roll Number: {t}, Name: {students_database[t]['name']}, Grade: {highest}")

def average_grade(students_database):
    if not students_database:
        print("No students in the database.")
        return
    total_grade = sum(student['grade'] for student in students_database.values())
    average = total_grade / len(students_database)
    print(f"Average Grade: {average:.2f}")

def display_students(students_database):
    if not students_database:
        print("No students in the database.")
        return
    print("Students in the database:")
    students_database = sorted(students_database.items(), key=lambda x: x[1]['grade'], reverse=True)
    for roll_number, student in students_database:
        print(f"Roll Number: {roll_number}, Name: {student['name']}, Grade: {student['grade']}")

def save_data():
    with open(FILE_PATH, "w") as file:
        json.dump(students_database, file, indent=4)
    print("Data saved successfully!")

load_data()

while True:
    print("\nMenu:")
    print("1. Add Student")
    print("2. Search Student")
    print("3. Remove Student")
    print("4. Update Marks")
    print("5. Show Topper")
    print("6. Average Grade")
    print("7. Display Students")
    print("8. Exit")
    
    choice = input("Enter your choice (1-8): ")
    
    if choice == '1':
        roll_number = input("Enter Roll Number: ")
        name = input("Enter Name: ")
        try:
            grade = float(input("Enter Grade: "))
            if 0 <= grade <= 100:
                add_student(students_database, roll_number, name, grade)
            else:
                print("Grade must be between 0 and 100")
        except ValueError:
            print("Invalid grade")
    elif choice == '2':
        roll_number = input("Enter Roll Number to search: ")
        search_student(students_database, roll_number)
    elif choice == '3':
        roll_number = input("Enter Roll Number to remove: ")
        remove_student(students_database, roll_number)
    elif choice == '4':
        roll_number = input("Enter Roll Number to update marks: ")
        try:
            new_grade = float(input("Enter New Grade: "))
            if 0 <= new_grade <= 100:
                update_marks(students_database, roll_number, new_grade)
            else:
                print("Grade must be between 0 and 100")
        except ValueError:
            print("Invalid grade")
    elif choice == '5':
        show_topper(students_database)
    elif choice == '6':
        average_grade(students_database)
    elif choice == '7':
        display_students(students_database)
    elif choice == '8':
        print("Exiting the program.")
        break
    else:
        print("Invalid choice. Please try again.")