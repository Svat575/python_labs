from collections.abc import Callable

from src.lab08.models import format_student, make_student, student_age, student_from_dict, update_student
from src.lab08.serialize import students_from_json, students_to_json

print("Tests:")

student1 = make_student("Человек Человеков Челечков", "2008-04-29", "БИВТ-26-6-8", 3.87)
student1_str = format_student(student1)
print(student1_str)
print(student_age(make_student("Человек Человеков Челечков", "2008-12-01", "БИВТ-26-6-8", 3.87), today="2026-12-01"))


student2 = make_student("Семенов Святослав Игоревич", "2008-06-04", "БИВТ-26-6-2", 4)
student2_str = format_student(student2)
print(student2_str)


student3 = student_from_dict(
    {
        "fio": "Нео Неонович Неон",
        "birthdate": "2008-04-07",
        "group": "БИВТ-26-6-67",
        "gpa": 2.5,
        "sex": "male",
        "city": "Moscow"
    }
)
print(student3)
student_upd = update_student(student3, gpa=3)
print(student_upd)


print("\nErrors:")

def err_wrapper(exc: Callable, *args, **kwargs):
    try:
        exc(*args, **kwargs)
    except Exception as ex:  # noqa: BLE001
        print(f"{type(ex).__name__}: {ex}")


err_wrapper(make_student, "Человек Человеков Челечков", "2008-29-29", "БИВТ-26-6-8", 3.87)
err_wrapper(make_student, "Человек Человеков Челечков", "2008-04-29", "БИВТ-26-6-8", "3.87")
err_wrapper(update_student, student1, city="Moscow")


students_to_json([student1, student2, student3], "data/lab08/students_output.json")
students_from_json("data/lab08/students_input.json")
err_wrapper(students_from_json, "data/lab08/students_bad.json")

