import csv
from datetime import date

today = date.today()

def mark_attendance():

    attendance_records = []

    try:
        with open("students.csv", "r") as file:

            reader = csv.DictReader(file)

            print("\n===== STUDENT ATTENDANCE SYSTEM =====\n")

            for student in reader:

                print(f"Student ID : {student['StudentID']}")
                print(f"Name       : {student['Name']}")
                print(f"Department : {student['Department']}")

                status = input(
                    "Enter P for Present or A for Absent: "
                ).upper()

                while status not in ["P", "A"]:

                    status = input(
                        "Invalid Input! Enter P or A: "
                    ).upper()

                attendance_records.append([
                    today,
                    student["StudentID"],
                    student["Name"],
                    "Present" if status == "P" else "Absent"
                ])

                print("-" * 40)

    except FileNotFoundError:

        print("students.csv file not found!")
        return

    with open(
        "attendance.csv",
        "a",
        newline=""
    ) as file:

        writer = csv.writer(file)

        writer.writerows(attendance_records)

    print("\nAttendance Saved Successfully!")

mark_attendance()