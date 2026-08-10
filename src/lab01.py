"""Lab 01 public functions.

Implement the published contract without changing the function names or
parameters. Keep this module free of input(), print(), files, and UI code.
"""


def classify_score(score: int) -> str:
    """Return ``red``, ``amber``, or ``green`` for a score from 0 to 100."""
    if type(score) != int:
        raise TypeError
    elif score >100:
        raise ValueError
    if score >=80 :
        return "green"
    elif score >=60:
        return "amber"
    elif score>=0:
        return "red"
    else:
        raise ValueError
    raise NotImplementedError("TODO: implement the Lab 01 score contract")


def format_student_record(name: str, score: int) -> str:
    """Return ``<trimmed name> | <score> | <classification>``."""
    cls=""
    if type(name)!=str:
        raise TypeError
    elif name.strip()=="":
        raise ValueError
    elif type(score) != int:
        raise TypeError
    elif score >100:
        raise ValueError
    if score >=80 :
        cls="green"
    elif score >=60:
        cls="amber"
    elif score>=0:
        cls="red"
    else:
        raise ValueError
    return f'{name.strip()} | {score} | {cls}'
    raise NotImplementedError("TODO: implement the Lab 01 record contract")