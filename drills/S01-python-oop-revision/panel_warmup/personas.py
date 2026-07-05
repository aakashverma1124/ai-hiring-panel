"""Interviewer persona hierarchy and the data objects they exchange.

Introduced: S01 (Python & OOP quick revision I).

OOP concepts on display here:
  * ``dataclass``   -> Candidate / Evaluation / Verdict (plain data holders)
  * ``Enum``        -> Recommendation (a fixed set of named choices)
  * ``ABC``         -> Interviewer (a contract subclasses must fulfil)
  * inheritance     -> the three concrete interviewers
  * ``property``    -> Evaluation.passed (derived, read-only attribute)
  * type hints      -> everywhere (mypy --strict clean)

There is deliberately NO randomness: scoring is a pure function of the answer text, so the
demo and the tests are fully reproducible. In the flagship, an LLM replaces this scoring — but
the shape (a persona asks a question, then returns a structured Evaluation) stays the same.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from enum import StrEnum

# A score is always clamped to this inclusive range.
MIN_SCORE = 0
MAX_SCORE = 10
# An interviewer "passes" a candidate at or above this bar.
PASS_BAR = 6


class Recommendation(StrEnum):
    """The committee's final call. ``StrEnum`` (3.11+) makes each member act like its str value."""

    STRONG_HIRE = "strong_hire"
    HIRE = "hire"
    NO_HIRE = "no_hire"
    STRONG_NO_HIRE = "strong_no_hire"


@dataclass(frozen=True)
class Candidate:
    """The person being interviewed.

    ``answers`` maps a *focus area* (e.g. ``"dsa"``) to what the candidate said about it.
    Using a dict keyed by focus lets each interviewer pull exactly its own answer.
    """

    name: str
    role: str
    answers: dict[str, str] = field(default_factory=dict)

    def answer_for(self, focus: str) -> str:
        """Return the candidate's answer for a focus area, or an empty string if silent."""
        return self.answers.get(focus, "")


@dataclass(frozen=True)
class Evaluation:
    """One interviewer's structured verdict on one candidate."""

    interviewer: str
    focus: str
    score: int
    notes: str

    @property
    def passed(self) -> bool:
        """Derived, read-only: did this interviewer clear the bar?"""
        return self.score >= PASS_BAR


@dataclass(frozen=True)
class Verdict:
    """The committee's aggregate decision."""

    recommendation: Recommendation
    average_score: float
    rationale: str


def _clamp(score: int) -> int:
    """Keep a score inside [MIN_SCORE, MAX_SCORE]."""
    return max(MIN_SCORE, min(MAX_SCORE, score))


def _score_by_keywords(answer: str, keywords: tuple[str, ...]) -> tuple[int, int]:
    """Deterministically score an answer by how many focus keywords it mentions.

    Returns ``(score, hits)``. The rubric (intentionally simple and teachable):
        base 3, +2 per keyword mentioned, +1 if the answer is reasonably detailed (>60 chars).
    """
    lowered = answer.lower()
    hits = sum(1 for kw in keywords if kw in lowered)
    detail_bonus = 1 if len(answer.strip()) > 60 else 0
    return _clamp(3 + 2 * hits + detail_bonus), hits


class Interviewer(ABC):
    """Abstract base class: the contract every interviewer persona must fulfil.

    Subclasses declare their ``focus`` and ``keywords`` and implement ``question`` and
    ``evaluate``. The ``interview`` method is shared: it pulls the candidate's answer for this
    persona's focus and turns it into an :class:`Evaluation`.
    """

    #: Set by each subclass — the area this persona probes (also the answers-dict key).
    focus: str
    #: Human-readable persona name.
    name: str
    #: Signal words this persona rewards hearing.
    keywords: tuple[str, ...]

    @abstractmethod
    def question(self) -> str:
        """Return the (fixed, scripted) question this persona asks."""

    @abstractmethod
    def evaluate(self, answer: str) -> Evaluation:
        """Turn a raw answer into a structured :class:`Evaluation`."""

    def interview(self, candidate: Candidate) -> Evaluation:
        """Ask this persona's question of a candidate and evaluate their answer."""
        return self.evaluate(candidate.answer_for(self.focus))

    def __repr__(self) -> str:  # nicer output in the demo and test failures
        return f"{type(self).__name__}(name={self.name!r}, focus={self.focus!r})"


class DSAInterviewer(Interviewer):
    """Grills the candidate on data structures & algorithms."""

    focus = "dsa"
    name = "Ada (DSA)"
    keywords = ("complexity", "time", "space", "hash", "binary", "recursion", "big-o")

    def question(self) -> str:
        return "Find the two numbers in an array that sum to a target. Walk me through complexity."

    def evaluate(self, answer: str) -> Evaluation:
        score, hits = _score_by_keywords(answer, self.keywords)
        notes = f"Mentioned {hits} of {len(self.keywords)} algorithmic signals."
        return Evaluation(self.name, self.focus, score, notes)


class SystemDesignInterviewer(Interviewer):
    """Explores architecture, trade-offs, and scale."""

    focus = "system_design"
    name = "Grace (System Design)"
    keywords = ("scale", "cache", "database", "queue", "load", "latency", "trade-off")

    def question(self) -> str:
        return "Design a URL shortener. How does it stay fast and available as it scales?"

    def evaluate(self, answer: str) -> Evaluation:
        score, hits = _score_by_keywords(answer, self.keywords)
        notes = f"Covered {hits} of {len(self.keywords)} design concerns."
        return Evaluation(self.name, self.focus, score, notes)


class BehavioralInterviewer(Interviewer):
    """Probes teamwork, ownership, and communication."""

    focus = "behavioral"
    name = "Alan (Behavioral)"
    keywords = ("team", "conflict", "ownership", "learned", "impact", "communicate", "mistake")

    def question(self) -> str:
        return "Tell me about a time you disagreed with a teammate. How did it resolve?"

    def evaluate(self, answer: str) -> Evaluation:
        score, hits = _score_by_keywords(answer, self.keywords)
        notes = f"Showed {hits} of {len(self.keywords)} behavioral signals."
        return Evaluation(self.name, self.focus, score, notes)
