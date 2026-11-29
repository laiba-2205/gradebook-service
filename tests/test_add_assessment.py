from unittest.mock import Mock

import pytest

from errors import ConflictError, ValidationError
from gradebook import add_assessment
from models import Assessment


def test_add_assessment_stores_assessment(state) -> None:
    save = Mock()
    assessment = Assessment("A3", "Exam", 50.0, 100.0)

    add_assessment(state, assessment, save)

    assert state["assessments"]["A3"] == {
        "id": "A3",
        "title": "Exam",
        "weight": 50.0,
        "total": 100.0,
    }
    save.assert_called_once_with()


def test_add_assessment_rejects_weight_over_100(state) -> None:
    save = Mock()
    assessment = Assessment("A3", "Exam", 70.0, 100.0)

    with pytest.raises(ValidationError, match="100"):
        add_assessment(state, assessment, save)

    assert "A3" not in state["assessments"]
    save.assert_not_called()


def test_add_assessment_rejects_existing_id(state) -> None:
    save = Mock()
    assessment = Assessment("A1", "Replacement quiz", 50.0, 100.0)

    with pytest.raises(ConflictError):
        add_assessment(state, assessment, save)

    assert state["assessments"]["A1"]["title"] == "Quiz 1"
    save.assert_not_called()


def test_failed_save_leaves_no_trace(state) -> None:
    def save() -> None:
        raise OSError("disk full")

    assessment = Assessment("A3", "Final", 10.0, 50.0)

    with pytest.raises(OSError, match="disk full"):
        add_assessment(state, assessment, save)

    assert "A3" not in state["assessments"]