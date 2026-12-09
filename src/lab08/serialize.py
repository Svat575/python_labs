import json

from src.lab08.models import student_to_dict, validate_student


def students_to_json(students: list[dict], path: str):
    """
    Dumps list to JSON-file.

    Args:

        students: list[dict]
        path: str
    """
    students = [student_to_dict(student) for student in students]

    with open(path, "w", encoding="utf-8") as f:
        json.dump(students, f, ensure_ascii=False, indent=2)

def students_from_json(path) -> list[dict]:
    """
    Loads from JSON-files..

    Args:
    
    path:
        Path to JSON-file.

    Returns:
        List of validated students.
            list [dict]
    """
    with open(path, "r", encoding="utf-8") as f:
        students = json.load(f)

    right_students = []

    for i, student in enumerate(students):
        try:
            validate_student(student)
            right_students.append(student)
        except ValueError as ex:
            raise ValueError(f"[{i}] {ex}")

    return right_students
