import json
from collections.abc import Callable


# Project DIFF: HARD
def logger(func: Callable[[], None]) -> Callable[[], object]:
    def wrapper(*args, **kwargs):
        print(func.__name__, args, kwargs)
        return func(*args, **kwargs)
    return wrapper


@logger
def stats(list_of_students: list) -> dict:
    """This function will return best and worst student and also average grade, the amount of students that coming from each city"""
    if not list_of_students:
        print("The list of students is empty")
        return {}

    def get_avg(student):
        grades = student.get('grades', [])
        return sum(grades) / len(grades) if grades else 0.0

    statistics = {}

    statistics['best'] = max(list_of_students, key=get_avg)
    statistics['worst'] = min(list_of_students, key=get_avg)

    all_grades = [g for s in list_of_students for g in s.get('grades', [])]
    statistics['average'] = sum(all_grades) / len(all_grades) if all_grades else 0.0

    statistics['cities'] = {}
    for student in list_of_students:
        city = student.get('city', 'Unknown')
        statistics['cities'][city] = statistics['cities'].get(city, 0) + 1

    print("\n--- Statistics ---")
    print(f"Best student: {statistics['best']['name']} (Average grade: {get_avg(statistics['best']):.2f})")
    print(f"Worst student: {statistics['worst']['name']} (Average grade: {get_avg(statistics['worst']):.2f})")
    print(f"Average grade: {statistics['average']:.2f}")
    print("Students by city:", statistics['cities'])
    print("-------------------\n")

    return statistics


@logger
def read_file(path: str) -> list:
    try:
        with open(path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
            return []

@logger
def save_students(path: str, list_of_students: list):
    with open(path, "w", encoding="utf-8") as file:
        json.dump(list_of_students, file, ensure_ascii=False, indent=2)
        print("Students saved successfully!")

@logger
def add_student(path: str, list_of_students: list, name: str, city: str):
    new_student = {"name": name, "grades": [], "city": city}
    list_of_students.append(new_student)
    save_students(path, list_of_students)

@logger
def add_grade(path: str, students: list, name: str, grade: float):
    if not 1 <= grade <= 6:
        print(f"Invalid grade {grade}. Must be between 1 and 6.")
        return
    for student in students:
        if student["name"] == name:
            student["grades"].append(grade)
            save_students(path, students)
            return
    print(f"Student '{name}' not found.")


def top_students(list_of_students: list, threshold: float = 4.5):
    """Генератор: выдаёт студентов со средним баллом >= threshold, по одному."""

    def get_avg(student):
        grades = student["grades"]
        return sum(grades) / len(grades) if grades else 0.0

    sorted_students = sorted(list_of_students, key=get_avg, reverse=True)

    for student in sorted_students:
        if get_avg(student) >= threshold:
            yield student

@logger
def main(list_of_students: list):
    """Main function to start the whole program"""

    print("Welcome to the student management system!")

    while True:
        print("Please choose an option:")
        print("1. Add a new student")
        print("2. Add a grade for a student")
        print("3. Show top students")
        print("4. Save students")
        print("5. Show statistics")
        print("0. Exit")

        user_option = input("What would you like to do? \n>").strip()

        if user_option == "0":
            print("Goodbye!")
            break
        elif user_option == "1":
            name = input("Enter the name of the student: \n>")
            city = input("Enter the city of the student: \n>")
            add_student("students.json", list_of_students, name, city)
        elif user_option == "2":
            name = input("Enter the name of the student: \n>")
            grade = float(input("Enter the grade: \n>"))
            add_grade("students.json", list_of_students, name, grade)
        elif user_option == "3":
            found = False
            for i, student in enumerate(top_students(list_of_students), 1):
                found = True
                print(f"\nTop student №{i}:")
                for key, value in student.items():
                    print(f"{key}: {value}")
            if not found:
                print("No students above the threshold.")
        elif user_option == "4":
            save_students("students.json", list_of_students)
        elif user_option == "5":
            stats(list_of_students)
        else:
            print("Invalid option. Please try again!")


FILE_NAME = "students.json"
students_list = read_file(FILE_NAME)

if __name__ == "__main__":
    main(students_list)