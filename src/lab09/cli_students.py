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
