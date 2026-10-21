import pytest

from errors import ValidationError
from gradebook import add_mark
from models import Assessment, Mark


@pytest.mark.parametrize("weight", [0, 100], ids=["minimum", "maximum"])
def test_assessment_weight_boundaries_are_accepted(weight: float) -> None:
    Assessment("A1", "Quiz", weight, 20)


@pytest.mark.parametrize(
    "weight",
    [-0.01, 100.01],
    ids=["below-minimum", "above-maximum"],
)
def test_assessment_weight_outside_boundaries_is_rejected(weight: float) -> None:
    with pytest.raises(ValidationError):
        Assessment("A1", "Quiz", weight, 20)


def test_assessment_total_minimum_positive_value_is_accepted() -> None:
    Assessment("A1", "Quiz", 10, 0.01)


def test_assessment_total_zero_is_rejected() -> None:
    with pytest.raises(ValidationError):
        Assessment("A1", "Quiz", 10, 0)


@pytest.mark.parametrize("score", [0, 20], ids=["minimum", "maximum"])
def test_add_mark_score_boundaries_are_accepted(state, score: float) -> None:
    add_mark(state, Mark("S1", "A1", score), lambda: "now", lambda: None)

    assert state["marks"][0]["score"] == score


@pytest.mark.parametrize(
    "score",
    [-0.01, 20.01],
    ids=["below-minimum", "above-maximum"],
)
def test_add_mark_score_outside_boundaries_is_rejected(state, score: float) -> None:
    with pytest.raises(ValidationError):
        add_mark(state, Mark("S1", "A1", score), lambda: "now", lambda: None)

    assert state["marks"] == []
