# Лабораторная работа №9

## Модуль CRUD
```py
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
```

## CLI-утилита
```py
import argparse
import sys

from src.lab08.models import format_student
from src.lab09.group import (
    add_student,
    find_students,
    list_students,
    remove_student,
    stats,
    update_student,
)


def build_parser() -> argparse.ArgumentParser:
    """
    Builds and configures argument parser for student management CLI.

    Input data
    ----------
    None

    Returns
    -------
    Configured ArgumentParser instance with subcommands.
        argparse.ArgumentParser
    """
    parser = argparse.ArgumentParser(
        description="CLI utility for managing student CSV database"
    )
    parser.add_argument(
        "--db",
        default="data/lab09/students.csv",
        help="Path to CSV storage file (default: data/lab09/students.csv)",
    )

    subparsers = parser.add_subparsers(dest="command", required=True)

    # Adding arguments
    p_add = subparsers.add_parser("add", help="Add a new student")
    p_add.add_argument("--fio", required=True, help="Full name of student")
    p_add.add_argument("--birthdate", required=True, help="Birthdate (YYYY-MM-DD)")
    p_add.add_argument("--group", required=True, help="Student group")
    p_add.add_argument("--gpa", required=True, help="Grade point average")

    p_list = subparsers.add_parser("list", help="List all students")
    p_list.add_argument(
        "--sort",
        choices=["fio", "gpa"],
        default=None,
        help="Sort field (fio or gpa)",
    )

    p_find = subparsers.add_parser("find", help="Find students by fio substring")
    p_find.add_argument("--q", required=True, help="Substring to search")

    p_remove = subparsers.add_parser("remove", help="Remove student by exact fio")
    p_remove.add_argument("--fio", required=True, help="Full name of student")

    p_update = subparsers.add_parser("update", help="Update existing student fields")
    p_update.add_argument("--fio", required=True, help="Full name of student to update")
    p_update.add_argument("--birthdate", help="New birthdate (YYYY-MM-DD)")
    p_update.add_argument("--group", help="New group")
    p_update.add_argument("--gpa", help="New GPA")

    subparsers.add_parser("stats", help="Show aggregated statistics for students")

    return parser


def main(argv: list[str] | None = None):
    """
    Entry point for CLI execution; parses arguments and executes CRUD or stats commands.

    Input data
    ----------
    argv: list[str] | None
        List of command-line arguments (defaults to sys.argv if None).

    Returns
    -------
    Exit status code (0 on success, 1 on error).
        int
    """
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        if args.command == "add":
            student_data = {
                "fio": args.fio,
                "birthdate": args.birthdate,
                "group": args.group,
                "gpa": float(args.gpa),
            }
            add_student(args.db, student_data)
            print(f"Student '{args.fio}' added successfully.")

        elif args.command == "list":
            students = list_students(args.db, sort_by=args.sort)
            if not students:
                print("Student list is empty.")
            else:
                for s in students:
                    print(format_student(s))

        elif args.command == "find":
            students = find_students(args.db, args.q)
            if not students:
                print("No matching students found.")
            else:
                for s in students:
                    print(format_student(s))

        elif args.command == "remove":
            deleted = remove_student(args.db, args.fio)
            print(f"Removed records: {deleted}")

        elif args.command == "update":
            fields: dict = {}
            if args.birthdate is not None:
                fields["birthdate"] = args.birthdate
            if args.group is not None:
                fields["group"] = args.group
            if args.gpa is not None:
                fields["gpa"] = float(args.gpa)

            if not fields:
                raise ValueError("No fields provided for update.")

            if update_student(args.db, args.fio, **fields):
                print(f"Student '{args.fio}' updated successfully.")
            else:
                print(f"Student '{args.fio}' not found.", file=sys.stderr)
                return 1

        elif args.command == "stats":
            data = stats(args.db)
            print(f"Total students: {data['count']}")
            print(
                f"GPA — min: {data['min_gpa']}, max: {data['max_gpa']}, avg: {data['avg_gpa']}"
            )
            print("Groups:")
            for grp, cnt in data["groups"].items():
                print(f"  {grp}: {cnt}")
            print("Top 5 students:")
            for idx, st in enumerate(data["top_5_students"], start=1):
                print(f"  {idx}. {st['fio']} ({st['gpa']})")

    except (ValueError, KeyError, OSError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
```

## Сценарий проверок

Исходный файл:
```csv
fio,birthdate,group,gpa
Иванов Иван,2007-10-10,БИВТ-26-6-1,4.3
```

Последовательный запуск команд в терминале:

### 1. Удаление студента и добавление новых
```bash
python -m src.lab09.cli_students remove --fio "Иванов Иван"
python -m src.lab09.cli_students add --fio "Иванов Иван Иванович" --birthdate "2007-10-10" --group "БИВТ-26-6-1" --gpa 4.3
python -m src.lab09.cli_students add --fio "Петрова Анна Сергеевна" --birthdate "2006-05-15" --group "БИВТ-26-6-2" --gpa 4.9
python -m src.lab09.cli_students add --fio "Сидоров Алексей Петрович" --birthdate "2007-02-20" --group "БИВТ-26-6-1" --gpa 3.8
```

| ![Скриншот №1](../../images/lab09/ex01.png "Удаление и добавление студентов") |
| :--: |
| Рис 1. Удаление и добавление студентов |

### 2. Проверка ошибки валидации GPA
```bash
python -m src.lab09.cli_students add --fio "Смирнов Олег Викторович" --birthdate "2007-01-01" --group "БИВТ-26-6-1" --gpa 6.5
```

| ![Скриншот №2](../../images/lab09/ex02.png "Ошибка при добавлении") |
| :--: |
| Рис 2. Ошибка при добавлении |

### 3. Вывод списка без сортировки и с сортировкой
```bash
python -m src.lab09.cli_students list
python -m src.lab09.cli_students list --sort fio
python -m src.lab09.cli_students list --sort gpa
```

| ![Скриншот №3](../../images/lab09/ex03.png "Вывод списка") |
| :--: |
| Рис 3. Вывод списка |

### 4. Поиск по подстроке без учёта регистра
```bash
python -m src.lab09.cli_students find --q "иван"
```

| ![Скриншот №4](../../images/lab09/ex04.png "Поиск по подстроке") |
| :--: |
| Рис 4. Поиск по подстроке |

### 5. Обновление данных существующего студента
```bash
python -m src.lab09.cli_students update --fio "Сидоров Алексей Петрович" --gpa 4.1 --group "БИВТ-26-6-2"
```

| ![Скриншот №5](../../images/lab09/ex05.png "Обновление данных") |
| :--: |
| Рис 5. Обновление данных |

### 6. Удаление записи и просмотр итоговой аналитики (задание со звёздочкой)
```bash
python -m src.lab09.cli_students remove --fio "Иванов Иван Иванович"
python -m src.lab09.cli_students stats
```

| ![Скриншот №6](../../images/lab09/ex06.png "Удаление и аналитика") |
| :--: |
| Рис 6. Удаление и аналитика |

## Итоговый файл


```csv
fio,birthdate,group,gpa
Петрова Анна Сергеевна,2006-05-15,БИВТ-26-6-2,4.9
Сидоров Алексей Петрович,2007-02-20,БИВТ-26-6-2,4.1
```
