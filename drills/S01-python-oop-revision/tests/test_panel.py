"""Tests for the hiring committee and the end-to-end panel run.

Introduced: S01 (Python & OOP quick revision I).
"""

from __future__ import annotations

import pytest
from panel_warmup.panel import HiringCommittee, run_panel
from panel_warmup.personas import (
    BehavioralInterviewer,
    Candidate,
    DSAInterviewer,
    Evaluation,
    Interviewer,
    Recommendation,
    SystemDesignInterviewer,
)


def test_committee_rejects_empty_evaluations() -> None:
    with pytest.raises(ValueError):
        HiringCommittee().decide([])


def test_all_strong_scores_yield_strong_hire() -> None:
    evaluations = [Evaluation(f"i{n}", "dsa", 9, "") for n in range(3)]
    verdict = HiringCommittee().decide(evaluations)
    assert verdict.recommendation is Recommendation.STRONG_HIRE
    assert verdict.average_score == 9.0


def test_single_failure_vetoes_strong_hire() -> None:
    # High average, but one interviewer failed -> capped at HIRE, never STRONG_HIRE.
    evaluations = [
        Evaluation("a", "dsa", 10, ""),
        Evaluation("b", "system_design", 10, ""),
        Evaluation("c", "behavioral", 5, ""),  # failed (below the pass bar)
    ]
    verdict = HiringCommittee().decide(evaluations)
    assert verdict.recommendation is Recommendation.HIRE


def test_low_scores_yield_strong_no_hire() -> None:
    evaluations = [Evaluation("a", "dsa", 2, ""), Evaluation("b", "behavioral", 3, "")]
    verdict = HiringCommittee().decide(evaluations)
    assert verdict.recommendation is Recommendation.STRONG_NO_HIRE


def test_run_panel_end_to_end_is_deterministic() -> None:
    candidate = Candidate(
        name="Priya Sharma",
        role="Backend Engineer Intern",
        answers={
            "dsa": (
                "Use a hash map for O(n) time and O(n) space; that beats the binary-search "
                "and brute-force approaches on time complexity."
            ),
            "system_design": (
                "I'd put a cache in front of the database, add a queue to absorb load, and "
                "accept the latency trade-off as we scale."
            ),
            "behavioral": "It went fine, nothing memorable.",
        },
    )
    interviewers: list[Interviewer] = [
        DSAInterviewer(),
        SystemDesignInterviewer(),
        BehavioralInterviewer(),
    ]
    verdict = run_panel(candidate, interviewers)

    # Strong technical + weak behavioral -> HIRE (the behavioral fail vetoes STRONG_HIRE).
    assert verdict.recommendation is Recommendation.HIRE
    assert verdict.average_score == 7.67
    assert "❌ Alan (Behavioral)" in verdict.rationale
