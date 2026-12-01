from report import build_report, letter_grade, weighted_score


def test_weighted_score_accepts_numeric_marks() -> None:
    assert weighted_score([10, 20.5, 5]) == 35.5


def test_weighted_score_accepts_mark_records() -> None:
    marks = [
        {"student": "S1", "assessment": "A1", "score": 15},
        {"student": "S1", "assessment": "A2", "score": 40},
    ]
    assert weighted_score(marks) == 55


def test_weighted_score_returns_zero_for_no_marks() -> None:
    assert weighted_score([]) == 0


def test_letter_grade_boundaries() -> None:
    assert letter_grade(85) == "A"
    assert letter_grade(84.9) == "B"
    assert letter_grade(70) == "B"
    assert letter_grade(69.9) == "C"
    assert letter_grade(50) == "C"
    assert letter_grade(49.9) == "F"


def test_build_report_from_lists() -> None:
    students = [
        {"id": "S1", "name": "Ayesha"},
        {"id": "S2", "name": "Bilal"},
    ]
    marks = [
        {"student": "S1", "assessment": "A1", "score": 18},
        {"student": "S2", "assessment": "A1", "score": 5},
    ]

    assert build_report(students, marks) == (
        "S1 Ayesha 18.0 F average 18.0 F\n"
        "S2 Bilal 5.0 F average 5.0 F\n"
    )


def test_build_report_accepts_gradebook_state() -> None:
    state = {
        "students": {
            "S1": {"id": "S1", "name": "Ayesha"},
        },
        "assessments": {},
        "marks": [
            {"student": "S1", "assessment": "A1", "score": 70},
        ],
    }

    assert build_report(state) == "S1 Ayesha 70.0 B average 70.0 B\n"


def test_build_report_calculates_total_and_average_grades() -> None:
    students = [{"id": "S1", "name": "Ayesha"}]
    marks = [
        {"student": "S1", "assessment": "A1", "score": 90},
        {"student": "S1", "assessment": "A2", "score": 80},
    ]

    assert build_report(students, marks) == "S1 Ayesha 170.0 A average 85.0 A\n"
