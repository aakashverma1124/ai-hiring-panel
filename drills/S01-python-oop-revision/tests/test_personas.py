"""Tests for the interviewer persona hierarchy.

Introduced: S01 (Python & OOP quick revision I).
"""

from __future__ import annotations

import pytest
from panel_warmup.personas import (
    BehavioralInterviewer,
    Candidate,
    DSAInterviewer,
    Evaluation,
    Interviewer,
    SystemDesignInterviewer,
)


def test_candidate_answer_for_missing_focus_is_empty() -> None:
    candidate = Candidate(name="Test", role="Intern", answers={"dsa": "hi"})
    assert candidate.answer_for("dsa") == "hi"
    assert candidate.answer_for("behavioral") == ""


def test_interviewer_is_abstract() -> None:
    with pytest.raises(TypeError):
        Interviewer()  # type: ignore[abstract]


def test_dsa_scores_higher_with_algorithmic_keywords() -> None:
    weak = DSAInterviewer().evaluate("it works")
    strong = DSAInterviewer().evaluate(
        "hash map gives O(n) time and space; better complexity than binary search or recursion"
    )
    assert strong.score > weak.score
    assert strong.passed
    assert not weak.passed


def test_evaluation_score_is_clamped_to_ten() -> None:
    # An answer hitting every keyword must not exceed the max score.
    answer = "scale cache database queue load latency trade-off " * 3
    evaluation = SystemDesignInterviewer().evaluate(answer)
    assert evaluation.score == 10


def test_passed_property_reflects_pass_bar() -> None:
    below = Evaluation("x", "dsa", 5, "")
    at_bar = Evaluation("x", "dsa", 6, "")
    assert not below.passed
    assert at_bar.passed


def test_interview_pulls_the_matching_focus_answer() -> None:
    candidate = Candidate(
        name="Priya",
        role="Intern",
        answers={"behavioral": "I took ownership of a conflict and learned from the impact"},
    )
    evaluation = BehavioralInterviewer().interview(candidate)
    assert evaluation.focus == "behavioral"
    assert evaluation.passed


def test_repr_includes_persona_type_and_focus() -> None:
    assert "DSAInterviewer" in repr(DSAInterviewer())
    assert "dsa" in repr(DSAInterviewer())
