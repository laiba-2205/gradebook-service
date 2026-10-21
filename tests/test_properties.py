from unittest.mock import patch

import pytest
from hypothesis import given
from hypothesis import strategies as st

import gradebook
from gradebook import add_mark
from models import Mark


@pytest.mark.xfail(strict=True, reason="duplicate marks are all counted")
@given(scores=st.lists(st.integers(min_value=0, max_value=20), min_size=1, max_size=5))
def test_percentage_does_not_exceed_assessment_weight(scores: list[int]) -> None:
    state = {
        "students": {"S1": {"id": "S1", "name": "Ayesha", "joined": ""}},
        "assessments": {
            "A1": {"id": "A1", "title": "Quiz", "weight": 10, "total": 20}
        },
        "marks": [],
    }
    for score in scores:
        add_mark(state, Mark("S1", "A1", score), lambda: "now", lambda: None)

    with patch.object(gradebook, "STATE", state):
        assert float(gradebook.pct("S1")) <= 10
