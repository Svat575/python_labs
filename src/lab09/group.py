import csv
from pathlib import Path

from src.lab08.models import STUDENT_FIELDS, student_from_dict, validate_student

HEADER = list(STUDENT_FIELDS)


def ensure_storage(path: str | Path) -> None:
    """
    Creates CSV storage file with header and missing parent directories if file does not exist.

    Input data
    ----------
    path: str | Path
        Path to the CSV file.

    Returns
    -------
    None
    """
    file_path = Path(path)
    if not file_path.exists():
        file_path.parent.mkdir(parents=True, exist_ok=True)
        with file_path.open("w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(HEADER)


def load_students(path: str | Path) -> list[dict]:
    """
    Reads student records from CSV and converts each row via student_from_dict.

    Input data
    ----------
    path: str | Path
        Path to the CSV file.

    Returns
    -------
    List of validated student records.
        list[dict]

    Raises
    ------
    ValueError: Incorrect header of CSV.
    ValueError: Unexpected collums in CSV-row.
    ValueError: Invalid student data in CSV row.
    """
    file_path = Path(path)
    ensure_storage(file_path)

    with file_path.open("r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames is None or list(reader.fieldnames) != HEADER:
            raise ValueError(f"Incorrect header of CSV. Expected: {HEADER}, but received: {reader.fieldnames}")

        students = []
        for row in reader:
            if None in row:
                raise ValueError("Unexpected collums in CSV-row.")
            try:
                gpa_val = float(row["gpa"])
            except (ValueError, TypeError):
                raise ValueError("invalid GPA")
            students.append(student_from_dict({**row, "gpa": gpa_val}))

    return students


def save_students(path: str | Path, students: list[dict]) -> None:
    """
    Overwrites CSV storage file with the provided list of students.

    Input data
    ----------
    path: str | Path
        Path to the CSV file.
    students: list[dict]
        List of student records to write.

    Returns
    -------
    None
    """
    file_path = Path(path)
    file_path.parent.mkdir(parents=True, exist_ok=True)

    with file_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=HEADER)
        writer.writeheader()
        for student in students:
            writer.writerow({
                "fio": student["fio"],
                "birthdate": student["birthdate"],
                "group": student["group"],
                "gpa": student["gpa"],
            })


def add_student(path: str | Path, student: dict) -> None:
    """
    Validates and appends a new student record to CSV storage (prevents duplicate fio).

    Input data
    ----------
    path: str | Path
        Path to the CSV file.
    student: dict
        Student record to add.

    Returns
    -------
    None

    Raises
    ------
    ValueError: Student with the same fio already exists.
    ValueError: Invalid student data.
    """
    normalized = student_from_dict(student)
    validate_student(normalized)

    students = load_students(path)
    if any(s["fio"] == normalized["fio"] for s in students):
        raise ValueError(f"Student '{normalized['fio']}' already exists.")

    students.append(normalized)
    save_students(path, students)


def list_students(path: str | Path, sort_by: str | None = None) -> list[dict]:
    """
    Returns list of all students with optional sorting by fio or gpa.

    Input data
    ----------
    path: str | Path
        Path to the CSV file.
    sort_by: str | None
        Sorting key ('fio', 'gpa', or None).

    Returns
    -------
    List of student records.
        list[dict]

    Raises
    ------
    ValueError: Unexpected sorting parametr.
    """
    if sort_by not in (None, "fio", "gpa"):
        raise ValueError(f"Unexpected sorting parametr: {sort_by}")

    students = load_students(path)
    if sort_by == "fio":
        return sorted(students, key=lambda s: s["fio"].lower())
    if sort_by == "gpa":
        return sorted(students, key=lambda s: s["gpa"], reverse=True)
    return students


def find_students(path: str | Path, substr: str) -> list[dict]:
    """
    Finds students by case-insensitive substring match in fio.

    Input data
    ----------
    path: str | Path
        Path to the CSV file.
    substr: str
        Substring to search for in full names.

    Returns
    -------
    List of matching student records.
        list[dict]
    """
    students = load_students(path)
    query = substr.lower()
    return [s for s in students if query in s["fio"].lower()]


def remove_student(path: str | Path, fio: str) -> int:
    """
    Removes all student records with an exact fio match and returns the count of removed records.

    Input data
    ----------
    path: str | Path
        Path to the CSV file.
    fio: str
        Exact full name of the student to remove.

    Returns
    -------
    Number of removed records.
        int
    """
    students = load_students(path)
    remaining = [s for s in students if s["fio"] != fio]
    removed_count = len(students) - len(remaining)

    if removed_count > 0:
        save_students(path, remaining)

    return removed_count


def update_student(path: str | Path, fio: str, **fields) -> bool:
    """
    Updates fields of the first matching student record by exact fio and validates the result.

    Input data
    ----------
    path: str | Path
        Path to the CSV file.
    fio: str
        Exact full name of the student to update.
    **fields:
        Fields and new values to update.

    Returns
    -------
    True if student was found and updated, False otherwise.
        bool

    Raises
    ------
    KeyError: Unexpected fields for update.
    ValueError: Invalid updated student data.
    """
    allowed_fields = set(HEADER)
    unknown_keys = set(fields.keys()) - allowed_fields
    if unknown_keys:
        raise KeyError(f"Unexpected fields for update: {', '.join(unknown_keys)}")

    students = load_students(path)
    for i, student in enumerate(students):
        if student["fio"] == fio:
            updated = {**student, **fields}
            normalized = student_from_dict(updated)
            validate_student(normalized)
            students[i] = normalized
            save_students(path, students)
            return True

    return False


def stats(path: str | Path) -> dict:
    """
    Collects extended analytics on students (count, min/max/avg GPA, group counts, top 5).

    Input data
    ----------
    path: str | Path
        Path to the CSV file.

    Returns
    -------
    Dictionary containing aggregated statistics.
        dict
    """
    students = load_students(path)
    count = len(students)

    if count == 0:
        return {
            "count": 0,
            "min_gpa": 0.0,
            "max_gpa": 0.0,
            "avg_gpa": 0.0,
            "groups": {},
            "top_5_students": [],
        }

    gpas = [s["gpa"] for s in students]
    groups: dict[str, int] = {}
    for s in students:
        grp = s["group"]
        groups[grp] = groups.get(grp, 0) + 1

    top_5 = sorted(students, key=lambda s: s["gpa"], reverse=True)[:5]

    return {
        "count": count,
        "min_gpa": min(gpas),
        "max_gpa": max(gpas),
        "avg_gpa": round(sum(gpas) / count, 2),
        "groups": groups,
        "top_5_students": [{"fio": s["fio"], "gpa": s["gpa"]} for s in top_5],
    }
