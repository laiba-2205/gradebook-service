import pytest

import gradebook


@pytest.mark.parametrize(
    ("marks", "expected"),
    [
        ([], "0"),
        ([{"student": "S1", "assessment": "A1", "score": 15, "at": ""}], "7.5"),
        ([{"student": "S1", "assessment": "A1", "score": 20, "at": ""}], "10.0"),
        ([{"student": "S1", "assessment": "A1", "score": 0, "at": ""}], "0.0"),
        (
            [
                {"student": "S1", "assessment": "A1", "score": 15, "at": ""},
                {"student": "S1", "assessment": "A2", "score": 40, "at": ""},
            ],
            "31.5",
        ),
    ],
    ids=["no-marks", "A1-score-15", "A1-score-20", "A1-score-0", "A1-and-A2"],
)
def test_percentage_for_marks(state, marks: list[dict], expected: str) -> None:
    state["marks"].extend(marks)

    result = gradebook.pct(state, "S1")

    assert result == expected


def test_mark_for_unknown_assessment_is_ignored(state) -> None:
    state["marks"].append(
        {"student": "S1", "assessment": "UNKNOWN", "score": 15, "at": ""}
    )

    result = gradebook.pct(state, "S1")

    assert result == "0"


def test_percentage_uses_supplied_state(state) -> None:
    state["marks"].append(
        {"student": "S1", "assessment": "A1", "score": 15, "at": ""}
    )

    assert gradebook.pct(state, "S1") == "7.5"


def test_percentage_is_independent_for_separate_states() -> None:
    first_state = {
        "assessments": {"A1": {"weight": 10, "total": 20}},
        "marks": [{"student": "S1", "assessment": "A1", "score": 15}],
    }
    second_state = {
        "assessments": {"A1": {"weight": 10, "total": 20}},
        "marks": [{"student": "S1", "assessment": "A1", "score": 10}],
    }

    first_result = gradebook.pct(first_state, "S1")
    second_result = gradebook.pct(second_state, "S1")

    assert first_result == "7.5"
    assert second_result == "5.0"
    assert gradebook.pct(first_state, "S1") == first_result
