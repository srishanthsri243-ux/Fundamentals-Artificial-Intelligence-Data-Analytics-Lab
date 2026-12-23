import csv
import json
# import requests 

# Step 1: Create a sample CSV file
data = [
    ["id", "name", "maths", "physics", "chemistry"],
    [1, "MAYURI", 88, 92, 79],
    [2, "SAGARIKA", 67, 74, 70],
    [3, "SHIVAPRIYA", 45, 52, 38],
    [4, "KEERTHANA", 95, 90, 98],
    [5, "HANSIKA", 58, 61, 66]
]

with open("students.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerows(data)

# Step 2: Read CSV and calculate total, percentage and grade
students = []

with open("students.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        total = (int(row["maths"]) +
                 int(row["physics"]) +
                 int(row["chemistry"]))

        percentage = round(total / 3, 2)

        if percentage >= 90:
            grade = "A+"
        elif percentage >= 75:
            grade = "A"
        elif percentage >= 60:
            grade = "B"
        elif percentage >= 40:
            grade = "C"
        else:
            grade = "F"

        student = {
            "id": int(row["id"]),
            "name": row["name"],
            "total": total,
            "percentage": percentage,
            "grade": grade
        }
        students.append(student)

# Step 3: Print result
print(json.dumps(students, indent=2))


