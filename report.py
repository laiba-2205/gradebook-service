from collections.abc import Sequence

GRADE_A = 85
GRADE_B = 70
GRADE_C = 50


def weighted_score(marks: Sequence[object]) -> float:
    """Return the sum of numeric scores."""
    total_score = 0.0
    for mark in marks:
        if isinstance(mark, (int, float)) and not isinstance(mark, bool):
            total_score += float(mark)
        elif isinstance(mark, dict):
            score = mark.get("score")
            if isinstance(score, (int, float)) and not isinstance(score, bool):
                total_score += float(score)
    return total_score


def letter_grade(score: float) -> str:
    if score >= GRADE_A:
        return "A"
    if score >= GRADE_B:
        return "B"
    if score >= GRADE_C:
        return "C"
    return "F"


def build_report(students: object, marks: object = None) -> str:
    """Build report lines from a student/mark state or separate collections."""
    if isinstance(students, dict) and marks is None:
        student_records = students.get("students", {})
        if isinstance(student_records, dict):
            student_list = list(student_records.values())
        elif isinstance(student_records, list):
            student_list = student_records
        else:
            student_list = []
        mark_records = students.get("marks", [])
    else:
        student_list = list(students) if isinstance(students, (list, tuple)) else []
        mark_records = list(marks) if isinstance(marks, (list, tuple)) else []

    if not isinstance(mark_records, list):
        mark_records = list(mark_records)

    report = ""
    for student in student_list:
        if not isinstance(student, dict):
            continue

        student_id = student.get("id")
        if not isinstance(student_id, str):
            continue

        student_marks = [
            mark
            for mark in mark_records
            if isinstance(mark, dict) and mark.get("student") == student_id
        ]
        total_score = weighted_score(student_marks)
        score = total_score
        average = total_score / len(student_marks) if student_marks else 0.0
        grade = letter_grade(score)
        average_grade = letter_grade(average)
        name = student.get("name", "")
        report += (
            f"{student_id} {name} {round(score, 1)} {grade} "
            f"average {round(average, 1)} {average_grade}\n"
        )

    return report
