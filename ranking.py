def top_student(marks: dict[str, float]) -> str:
    """Return the name of the student with the highest percentage."""
    if not marks:
        raise ValueError("marks must not be empty")
    return max(marks, key=lambda name: marks[name])


def class_average(marks: dict[str, float]) -> float:
    """Return the average percentage of the class."""
    total = 0.0
    for percentage in marks.values():
        total += percentage
    return total / len(marks)


def honour_list(name: str, names: list[str] = []) -> list[str]:
    """Add a name to the list and return it."""
    names.append(name)
    return names
