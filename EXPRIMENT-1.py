import csv
import json
import requests
students = [
    [101, "Asha", 85, 90, 88],
    [102, "Rahul", 72, 68, 75],
    [103, "Priya", 95, 92, 96],
    [104, "Arjun", 58, 64, 60],
    [105, "Sneha", 78, 82, 80]
]

with open("students.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow(["ID", "Name", "Python", "Maths", "Science"])
    writer.writerows(students)

print("CSV file created successfully")
def calculate_grade(average):
    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    else:
        return "F"


student_results = []

with open("students.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        marks = [
            int(row["Python"]),
            int(row["Maths"]),
            int(row["Science"])
        ]

        total = sum(marks)
        average = total / 3
        grade = calculate_grade(average)

        result = {
            "ID": int(row["ID"]),
            "Name": row["Name"],
            "Total": total,
            "Average": round(average, 2),
            "Grade": grade
        }

        student_results.append(result)

for student in student_results:
    print(student)
    url = "https://jsonplaceholder.typicode.com/users"

try:
    response = requests.get(url, timeout=10)
    response.raise_for_status()

    api_data = response.json()

    print("API Data:")
    print(json.dumps(api_data[:5], indent=4))

except requests.RequestException:
    api_data = [
        {"id": 1, "name": "Asha", "city": "Hyderabad"},
        {"id": 2, "name": "Rahul", "city": "Warangal"},
        {"id": 3, "name": "Priya", "city": "Karimnagar"},
        {"id": 4, "name": "Arjun", "city": "Nizamabad"},
        {"id": 5, "name": "Sneha", "city": "Khammam"}
    ]

    print("Using sample JSON data")
    combined_data = []

for i, student in enumerate(student_results):

    api_user = api_data[i]

    result = {
        **student,
        "API_Name": api_user.get("name", "Unknown"),
        "City": api_user.get("address", {}).get(
            "city",
            api_user.get("city", "Unknown")
        )
    }
    combined_data.append(result)

print(json.dumps(combined_data, indent=4))
with open("student_results.json", "w") as file:
    json.dump(combined_data, file, indent=4)

print("JSON file saved successfully!")