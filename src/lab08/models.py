from datetime import date

STUDENT_FIELDS = ("fio", "birthdate", "group", "gpa")

def make_student(fio, birthdate, group, gpa):
    """
    Creates student.
    
    Args:
        fio:
            Full name of student
        birthdate:
            Birthday
        group:
            Name of group
        gpa:
            GPA

    Returns:
        Record of student.
    """
    student_candidate = {"fio": fio, "birthdate": birthdate, "group": group, "gpa": gpa}
    validate_student(student_candidate)
    return student_candidate

def validate_student(rec: dict) -> None:
    """
    Validates student.
    
    Args:
    rec: dict
        Input record.

    Returns:
        None

    Raises:
        ValueError: invalid format of student's data
        ValueError: invalid fio
        ValueError: invalid birthday date
        ValueError: invalid birthday date
        ValueError: invalid group
        ValueError: invalid GPA
    """
    fio, birthdate, group, gpa = rec.values()

    if set(rec) != set(STUDENT_FIELDS):
        raise ValueError("invalid format of student's data")

    if not isinstance(fio, str) or fio.strip() == "":
        raise ValueError("invalid fio")

    if not isinstance(birthdate, str):
        raise ValueError("invalid birthday date")  # noqa: TRY004

    try:
        dt = date.fromisoformat(birthdate)
        if dt > date.today():
            raise ValueError
    except ValueError:
        raise ValueError("invalid birthday date")

    if ( not isinstance(group, str) ) or group.strip() == "":
        raise ValueError("invalid group")

    if not ( isinstance(gpa, (float, int)) ) or ( not (0 <= gpa <= 5) ) or ( str(gpa) in ["True", "False"] ):
        raise ValueError("invalid GPA")

def student_age(rec: dict, today=None) -> int:
    """
    Age of student on date.

    Args: 
        rec: dict
            Validated record of student.
        today = None:
            Date in ISO-formatted string.

    Returns:
        Age of student.
        int

    Raises:
        ValueError: invalid birthdate.
    """

    if today is None:
        today = date.today()
    else:
        if not isinstance(today, str):
            raise ValueError("invalid birthdate")
        today = date.fromisoformat(today)

    dt = date.fromisoformat(rec["birthdate"])

    return today.year - dt.year - ( (today.month, today.day) <= (dt.month, dt.day) )

def format_student(rec: dict) -> str:
    """
    Return string about student.
    
    Args:
        rec: dict
            Validated record of student.

    Returns:
        Formated string.
    """
    fio_parts = rec["fio"].strip().split()
    iniz = f"{fio_parts[0]} {fio_parts[1][0]}. {fio_parts[2][0]}."
    return f"{iniz} ({rec["group"].strip()}), {student_age(rec)} лет, GPA {float(rec["gpa"])}"

def student_to_dict(rec: dict) -> dict:
    """
    Transforms student to dict.
    
    Args:
        rec: dict
            Record of student.

    Returns:
        Student as dict.

    Raises:
        ValueError
    """
    validate_student(rec)
    return rec.copy()

def student_from_dict(d: dict) -> dict:
    """
    Gets student form dict.
    
    Args:
        d: dict

    Returns:
        Validated record of student.

    Raises:
        ValueError
    """
    student: dict = {}

    for key in STUDENT_FIELDS:
        student.update({key: d[key]})

    validate_student(student)

    student["gpa"] = float(student["gpa"])

    return student

def update_student(rec, **fields) -> dict:
    """
    Updates student.
    
    Args:
    rec:
        Fields to update.

    Returns:
        New record of student.
    """
    new_student = student_to_dict(rec)

    for key, value in fields.items():
        if key in STUDENT_FIELDS:
            new_student[key] = value
        else:
            raise ValueError("invalid key")

    return new_student
