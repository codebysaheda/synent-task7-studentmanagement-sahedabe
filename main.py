import json
from pathlib import Path

DATA = Path(__file__).with_name("students.json")

def load():
    return json.loads(DATA.read_text(encoding="utf-8")) if DATA.exists() else {}

def save(students):
    temp = DATA.with_suffix(".tmp")
    temp.write_text(json.dumps(students, indent=2), encoding="utf-8")
    temp.replace(DATA)

def details():
    name = input("Name: ").strip()
    course = input("Course: ").strip()
    if not name or not course:
        raise ValueError("Name and course are required.")
    marks = float(input("Marks (0-100): "))
    if not 0 <= marks <= 100:
        raise ValueError("Marks must be between 0 and 100.")
    return {"name": name, "course": course, "marks": marks}

def main():
    try:
        students = load()
    except (OSError, ValueError):
        print("Cannot read student data. Check the JSON file.")
        return
    while True:
        print("\n1. Add  2. Update  3. Delete  4. View  5. Exit")
        choice = input("Choose: ").strip()
        if choice == "5":
            break
        if choice == "4":
            if not students:
                print("No records.")
            for roll, record in students.items():
                print(roll, record["name"], record["course"], record["marks"])
            continue
        if choice not in ("1", "2", "3"):
            print("Invalid choice.")
            continue
        roll = input("Roll number: ").strip()
        if not roll or (choice == "1" and roll in students) or (choice != "1" and roll not in students):
            print("Invalid, duplicate or missing roll number.")
            continue
        try:
            updated = students.copy()
            if choice == "3":
                del updated[roll]
            else:
                updated[roll] = details()
            save(updated)
            students = updated
            print("Record saved.")
        except (ValueError, OSError) as error:
            print(error)

if __name__ == "__main__":
    main()
