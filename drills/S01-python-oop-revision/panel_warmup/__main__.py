"""Runnable demo: a tiny, deterministic mock hiring panel.

Introduced: S01 (Python & OOP quick revision I).

Run it with:  ``uv run python -m panel_warmup``

No LLM, no network — just the OOP objects from this drill, wired end to end so you can see the
persona → evaluation → committee-verdict flow that the flagship grows into.
"""

from __future__ import annotations

from panel_warmup.panel import run_panel
from panel_warmup.personas import (
    BehavioralInterviewer,
    Candidate,
    DSAInterviewer,
    Interviewer,
    SystemDesignInterviewer,
)


def build_demo_candidate() -> Candidate:
    """A candidate who is technically strong but gives a weak behavioral answer."""
    return Candidate(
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


def main() -> None:
    candidate = build_demo_candidate()
    interviewers: list[Interviewer] = [
        DSAInterviewer(),
        SystemDesignInterviewer(),
        BehavioralInterviewer(),
    ]

    print(f"=== The Panel (warm-up) — interviewing {candidate.name} for {candidate.role} ===\n")
    for interviewer in interviewers:
        print(f"[{interviewer.name}] {interviewer.question()}")
    print()

    verdict = run_panel(candidate, interviewers)

    print("--- Committee verdict ---")
    print(verdict.rationale)
    print(f"\nDecision: {verdict.recommendation.value.upper()} (avg {verdict.average_score}/10)")


if __name__ == "__main__":
    main()
