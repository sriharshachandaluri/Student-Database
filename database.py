import json
import os
import tkinter as tk
from tkinter import ttk, messagebox
import matplotlib.pyplot as plt


# =========================================================
# DATABASE SETUP
# =========================================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILE_PATH = os.path.join(BASE_DIR, "students.json")

students_database = {}


# =========================================================
# DATABASE FUNCTIONS
# =========================================================

def load_data():
    global students_database

    try:
        with open(FILE_PATH, "r") as file:
            students_database = json.load(file)

        # Convert grades back to numbers if necessary
        for student in students_database.values():
            student["grade"] = float(student["grade"])

    except FileNotFoundError:
        students_database = {}
        save_data()

    except json.JSONDecodeError:
        students_database = {}
        messagebox.showwarning(
            "Warning",
            "Data file is corrupted. Starting with an empty database."
        )


def save_data():
    with open(FILE_PATH, "w") as file:
        json.dump(students_database, file, indent=4)


def add_student(roll_number, name, grade):
    if roll_number in students_database:
        messagebox.showerror(
            "Error",
            "Roll number already exists."
        )
        return False

    students_database[roll_number] = {
        "name": name,
        "grade": grade
    }

    save_data()
    return True


def search_student(roll_number):
    return students_database.get(roll_number)


def remove_student(roll_number):
    if roll_number not in students_database:
        return False

    del students_database[roll_number]
    save_data()
    return True


def update_marks(roll_number, new_grade):
    if roll_number not in students_database:
        return False

    students_database[roll_number]["grade"] = new_grade
    save_data()
    return True


def get_topper():
    if not students_database:
        return None

    return max(
        students_database.items(),
        key=lambda x: x[1]["grade"]
    )


def get_average():
    if not students_database:
        return 0

    total = sum(
        student["grade"]
        for student in students_database.values()
    )

    return total / len(students_database)


# =========================================================
# GUI FUNCTIONS
# =========================================================

def clear_inputs():
    roll_entry.delete(0, tk.END)
    name_entry.delete(0, tk.END)
    grade_entry.delete(0, tk.END)


def refresh_table():
    # Clear table
    for item in student_table.get_children():
        student_table.delete(item)

    # Sort students by grade
    sorted_students = sorted(
        students_database.items(),
        key=lambda x: x[1]["grade"],
        reverse=True
    )

    # Add students to table
    for roll_number, student in sorted_students:
        student_table.insert(
            "",
            tk.END,
            values=(
                roll_number,
                student["name"],
                f"{student['grade']:.2f}"
            )
        )

    update_statistics()


def update_statistics():
    total = len(students_database)
    average = get_average()

    total_label.config(text=f"Total Students\n{total}")
    average_label.config(text=f"Average Grade\n{average:.2f}")

    topper = get_topper()

    if topper:
        roll, student = topper
        topper_label.config(
            text=f"Topper\n{student['name']} ({student['grade']:.2f})"
        )
    else:
        topper_label.config(text="Topper\n-")

    passed = sum(
        1
        for student in students_database.values()
        if student["grade"] >= 40
    )

    passed_label.config(
        text=f"Passed\n{passed}"
    )


def add_student_gui():
    roll_number = roll_entry.get().strip()
    name = name_entry.get().strip()
    grade_text = grade_entry.get().strip()

    if not roll_number or not name or not grade_text:
        messagebox.showwarning(
            "Missing Information",
            "Please fill in all fields."
        )
        return

    try:
        grade = float(grade_text)
    except ValueError:
        messagebox.showerror(
            "Invalid Grade",
            "Grade must be a number."
        )
        return

    if grade < 0 or grade > 100:
        messagebox.showerror(
            "Invalid Grade",
            "Grade must be between 0 and 100."
        )
        return

    if add_student(roll_number, name, grade):
        messagebox.showinfo(
            "Success",
            f"Student {name} added successfully!"
        )

        clear_inputs()
        refresh_table()


def search_student_gui():
    roll_number = roll_entry.get().strip()

    if not roll_number:
        messagebox.showwarning(
            "Input Required",
            "Enter a roll number to search."
        )
        return

    student = search_student(roll_number)

    if student:
        name_entry.delete(0, tk.END)
        name_entry.insert(0, student["name"])

        grade_entry.delete(0, tk.END)
        grade_entry.insert(0, student["grade"])

        messagebox.showinfo(
            "Student Found",
            f"Name: {student['name']}\n"
            f"Grade: {student['grade']}"
        )
    else:
        messagebox.showerror(
            "Not Found",
            "Student not found."
        )


def update_student_gui():
    roll_number = roll_entry.get().strip()
    grade_text = grade_entry.get().strip()

    if not roll_number or not grade_text:
        messagebox.showwarning(
            "Missing Information",
            "Enter roll number and new grade."
        )
        return

    try:
        new_grade = float(grade_text)
    except ValueError:
        messagebox.showerror(
            "Invalid Grade",
            "Grade must be a number."
        )
        return

    if new_grade < 0 or new_grade > 100:
        messagebox.showerror(
            "Invalid Grade",
            "Grade must be between 0 and 100."
        )
        return

    if update_marks(roll_number, new_grade):
        messagebox.showinfo(
            "Success",
            "Student marks updated successfully!"
        )

        refresh_table()
        clear_inputs()

    else:
        messagebox.showerror(
            "Not Found",
            "Student not found."
        )


def remove_student_gui():
    roll_number = roll_entry.get().strip()

    if not roll_number:
        messagebox.showwarning(
            "Input Required",
            "Enter a roll number."
        )
        return

    if roll_number not in students_database:
        messagebox.showerror(
            "Not Found",
            "Student not found."
        )
        return

    student_name = students_database[roll_number]["name"]

    confirm = messagebox.askyesno(
        "Confirm Delete",
        f"Remove {student_name} from the database?"
    )

    if confirm:
        remove_student(roll_number)

        messagebox.showinfo(
            "Success",
            "Student removed successfully."
        )

        clear_inputs()
        refresh_table()


def show_topper_gui():
    topper = get_topper()

    if not topper:
        messagebox.showinfo(
            "Topper",
            "No students in the database."
        )
        return

    roll_number, student = topper

    messagebox.showinfo(
        "Topper",
        f"🏆 Topper\n\n"
        f"Name: {student['name']}\n"
        f"Roll Number: {roll_number}\n"
        f"Grade: {student['grade']:.2f}"
    )


# =========================================================
# GRAPH
# =========================================================

def show_graph():
    if not students_database:
        messagebox.showinfo(
            "Statistics",
            "No student data available."
        )
        return

    names = []
    grades = []

    for student in students_database.values():
        names.append(student["name"])
        grades.append(student["grade"])

    plt.figure(figsize=(10, 6))

    bars = plt.bar(names, grades)

    plt.title("Student Grade Statistics")
    plt.xlabel("Students")
    plt.ylabel("Grade")
    plt.ylim(0, 100)

    plt.xticks(rotation=45)

    # Display grade above each bar
    for bar, grade in zip(bars, grades):
        plt.text(
            bar.get_x() + bar.get_width() / 2,
            grade + 1,
            f"{grade:.1f}",
            ha="center"
        )

    plt.tight_layout()
    plt.show()


def show_distribution():
    if not students_database:
        messagebox.showinfo(
            "Statistics",
            "No student data available."
        )
        return

    grades = [
        student["grade"]
        for student in students_database.values()
    ]

    ranges = [
        "0-39",
        "40-59",
        "60-79",
        "80-100"
    ]

    counts = [
        sum(0 <= grade < 40 for grade in grades),
        sum(40 <= grade < 60 for grade in grades),
        sum(60 <= grade < 80 for grade in grades),
        sum(80 <= grade <= 100 for grade in grades)
    ]

    plt.figure(figsize=(8, 6))

    bars = plt.bar(ranges, counts)

    plt.title("Grade Distribution")
    plt.xlabel("Grade Range")
    plt.ylabel("Number of Students")

    for bar, count in zip(bars, counts):
        plt.text(
            bar.get_x() + bar.get_width() / 2,
            count + 0.1,
            str(count),
            ha="center"
        )

    plt.tight_layout()
    plt.show()


# =========================================================
# MAIN WINDOW
# =========================================================

root = tk.Tk()

root.title("Student Database Management System")
root.geometry("1000x700")
root.minsize(900, 600)


# =========================================================
# STYLE
# =========================================================

style = ttk.Style()

try:
    style.theme_use("clam")
except:
    pass

style.configure(
    "Treeview",
    rowheight=35,
    font=("Arial", 11)
)

style.configure(
    "Treeview.Heading",
    font=("Arial", 11, "bold")
)

style.configure(
    "TButton",
    font=("Arial", 10, "bold"),
    padding=8
)


# =========================================================
# TITLE
# =========================================================

title = tk.Label(
    root,
    text="STUDENT DATABASE",
    font=("Arial", 24, "bold")
)

title.pack(pady=20)


# =========================================================
# STATISTICS
# =========================================================

stats_frame = tk.Frame(root)

stats_frame.pack(fill="x", padx=30, pady=10)

total_label = tk.Label(
    stats_frame,
    text="Total Students\n0",
    font=("Arial", 14, "bold"),
    relief="groove",
    padx=30,
    pady=15
)

total_label.pack(side="left", expand=True, fill="x", padx=5)


average_label = tk.Label(
    stats_frame,
    text="Average Grade\n0",
    font=("Arial", 14, "bold"),
    relief="groove",
    padx=30,
    pady=15
)

average_label.pack(side="left", expand=True, fill="x", padx=5)


topper_label = tk.Label(
    stats_frame,
    text="Topper\n-",
    font=("Arial", 14, "bold"),
    relief="groove",
    padx=30,
    pady=15
)

topper_label.pack(side="left", expand=True, fill="x", padx=5)


passed_label = tk.Label(
    stats_frame,
    text="Passed\n0",
    font=("Arial", 14, "bold"),
    relief="groove",
    padx=30,
    pady=15
)

passed_label.pack(side="left", expand=True, fill="x", padx=5)


# =========================================================
# INPUT AREA
# =========================================================

input_frame = tk.Frame(root)

input_frame.pack(fill="x", padx=30, pady=20)


tk.Label(
    input_frame,
    text="Roll Number"
).grid(row=0, column=0, padx=5, pady=5)

roll_entry = ttk.Entry(input_frame, width=20)

roll_entry.grid(row=0, column=1, padx=5)


tk.Label(
    input_frame,
    text="Name"
).grid(row=0, column=2, padx=5)

name_entry = ttk.Entry(input_frame, width=20)

name_entry.grid(row=0, column=3, padx=5)


tk.Label(
    input_frame,
    text="Grade"
).grid(row=0, column=4, padx=5)

grade_entry = ttk.Entry(input_frame, width=15)

grade_entry.grid(row=0, column=5, padx=5)


# =========================================================
# BUTTONS
# =========================================================

button_frame = tk.Frame(root)

button_frame.pack(pady=10)


ttk.Button(
    button_frame,
    text="Add Student",
    command=add_student_gui
).grid(row=0, column=0, padx=5)


ttk.Button(
    button_frame,
    text="Search",
    command=search_student_gui
).grid(row=0, column=1, padx=5)


ttk.Button(
    button_frame,
    text="Update Marks",
    command=update_student_gui
).grid(row=0, column=2, padx=5)


ttk.Button(
    button_frame,
    text="Remove",
    command=remove_student_gui
).grid(row=0, column=3, padx=5)


ttk.Button(
    button_frame,
    text="Topper",
    command=show_topper_gui
).grid(row=0, column=4, padx=5)


ttk.Button(
    button_frame,
    text="Grade Graph",
    command=show_graph
).grid(row=0, column=5, padx=5)


ttk.Button(
    button_frame,
    text="Distribution",
    command=show_distribution
).grid(row=0, column=6, padx=5)


# =========================================================
# STUDENT TABLE
# =========================================================

table_frame = tk.Frame(root)

table_frame.pack(
    fill="both",
    expand=True,
    padx=30,
    pady=20
)


columns = (
    "Roll Number",
    "Name",
    "Grade"
)

student_table = ttk.Treeview(
    table_frame,
    columns=columns,
    show="headings"
)


student_table.heading(
    "Roll Number",
    text="Roll Number"
)

student_table.heading(
    "Name",
    text="Name"
)

student_table.heading(
    "Grade",
    text="Grade"
)


student_table.column(
    "Roll Number",
    anchor="center",
    width=150
)

student_table.column(
    "Name",
    anchor="center",
    width=300
)

student_table.column(
    "Grade",
    anchor="center",
    width=150
)


scrollbar = ttk.Scrollbar(
    table_frame,
    orient="vertical",
    command=student_table.yview
)

student_table.configure(
    yscrollcommand=scrollbar.set
)


student_table.pack(
    side="left",
    fill="both",
    expand=True
)

scrollbar.pack(
    side="right",
    fill="y"
)


# =========================================================
# START APPLICATION
# =========================================================

load_data()
refresh_table()

root.mainloop()