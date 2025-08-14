import json
FILENAME = "students.json"
def save_students():
    students = [
        {"name": "Ahmad", "roll_no": 79, "marks": 90},
        {"name": "Sameer", "roll_no": 22, "marks": 68},
        {"name": "hamza", "roll_no": 13, "marks": 87}
    ]
    with open(FILENAME, "w", encoding="utf-8") as file:
        json.dump(students, file, indent=4)
    print("Student records saved to", FILENAME)
def load_students():
    try:
        with open(FILENAME, "r", encoding="utf-8") as file:
            students = json.load(file)
        return students
    except FileNotFoundError:
        print("Error: No student record file found.")
        return []
def print_students(students):
    if not students:
        print("No student records to display.")
        return
    print("\nStudent Records:")
    for student in students:
        print(f"Name: {student['name']}, Roll No: {student['roll_no']}, Marks: {student['marks']}")
save_students()          
data = load_students()     
print_students(data)     
