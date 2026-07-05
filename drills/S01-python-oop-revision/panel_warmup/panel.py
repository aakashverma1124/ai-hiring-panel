"""The hiring committee: aggregate interviewer evaluations into one verdict.

Introduced: S01 (Python & OOP quick revision I).

This is the S1-era stand-in for the flagship's Hiring Committee agent (S46). Here it is a plain
class with deterministic rules; later it becomes an LLM agent that *debates* the verdict. The
public shape — feed it a list of :class:`Evaluation`, get back a :class:`Verdict` — is designed
to survive that upgrade.
"""

from __future__ import annotations

from panel_warmup.personas import (
    Candidate,
    Evaluation,
    Interviewer,
    Recommendation,
    Verdict,
)


class HiringCommittee:
    """Turns a set of per-interviewer evaluations into a single recommendation.

    The rule (deterministic, teachable): map the *average* score to a band, but veto up to a
    STRONG_HIRE if any single interviewer failed the candidate (a real committee rarely
    strong-hires over an objection).
    """

    def decide(self, evaluations: list[Evaluation]) -> Verdict:
        if not evaluations:
            raise ValueError("Cannot decide with zero evaluations.")

        average = sum(e.score for e in evaluations) / len(evaluations)
        any_failed = any(not e.passed for e in evaluations)
        recommendation = self._band(average, any_failed)
        rationale = self._explain(evaluations, average, recommendation)
        return Verdict(recommendation, round(average, 2), rationale)

    @staticmethod
    def _band(average: float, any_failed: bool) -> Recommendation:
        if average >= 8.5 and not any_failed:
            return Recommendation.STRONG_HIRE
        if average >= 6.0:
            return Recommendation.HIRE
        if average >= 4.0:
            return Recommendation.NO_HIRE
        return Recommendation.STRONG_NO_HIRE

    @staticmethod
    def _explain(
        evaluations: list[Evaluation], average: float, recommendation: Recommendation
    ) -> str:
        lines = [f"Average score {average:.2f} → {recommendation.value}."]
        for e in evaluations:
            mark = "✅" if e.passed else "❌"
            lines.append(f"  {mark} {e.interviewer}: {e.score}/10 — {e.notes}")
        return "\n".join(lines)


def run_panel(
    candidate: Candidate,
    interviewers: list[Interviewer],
    committee: HiringCommittee | None = None,
) -> Verdict:
    """Run every interviewer against a candidate, then let the committee decide.

    This mirrors the flagship's end-to-end flow in miniature: interview → structured
    evaluations → committee verdict.
    """
    committee = committee or HiringCommittee()
    evaluations = [interviewer.interview(candidate) for interviewer in interviewers]
    return committee.decide(evaluations)
