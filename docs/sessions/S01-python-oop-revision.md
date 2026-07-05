# S01 — Python & OOP Quick Revision I

> **Foundation Drill · throwaway · lives in `drills/S01-python-oop-revision/`**
> This is the *reference pattern* for every session doc: read only this file and you can
> reproduce the session from scratch.

---

## Goal

By the end of this session you will have a small, tested Python package — `panel_warmup` — that
models a **mock hiring panel** using core OOP: an abstract `Interviewer` base class, three
concrete interviewer personas, and a `HiringCommittee` that turns their scores into a verdict.
No LLM, no internet — just Python. It runs and prints a deterministic verdict.

This drill is throwaway, but it is **not** random: it deliberately sketches the persona model
that the flagship product ("The Panel") grows into real AI agents much later (S39, S46).

---

## Concepts (the theory, explained simply)

Object-oriented programming is about bundling **data + the behaviour that acts on it** into
**objects**. Four ideas you'll use today:

**1. Class & object.** A *class* is a cookie-cutter; an *object* is a cookie.
`DSAInterviewer` is the cutter; `DSAInterviewer()` is one interviewer you can use.

**2. Dataclass = a tidy data holder.** When a class mostly just *holds fields*, `@dataclass`
writes the boilerplate (`__init__`, `__repr__`, `__eq__`) for you.

```python
from dataclasses import dataclass

@dataclass(frozen=True)   # frozen = immutable, like a receipt you can't edit
class Evaluation:
    interviewer: str
    score: int
```

**3. Enum = a fixed menu.** When a value can only be one of a few named choices, an `Enum`
prevents typos. `Recommendation.HIRE` beats the string `"hier"`.

**4. Abstract base class (ABC) = a contract.** An ABC says *"every interviewer MUST have a
`question()` and an `evaluate()` method"* but refuses to be created itself. It's a job
description, not an employee.

```
        Interviewer (ABC)          ← the contract: question() + evaluate()
        ├── DSAInterviewer         ← fills in the contract its own way
        ├── SystemDesignInterviewer
        └── BehavioralInterviewer
```

Because they share the contract, code that uses an `Interviewer` doesn't care *which* one it
got — that's **polymorphism**, and it's exactly how the real panel later swaps a scripted
interviewer for an AI agent without changing the caller.

**5. Property = a computed attribute.** `evaluation.passed` looks like data but is calculated
on the fly (`score >= 6`). Read-only, no parentheses.

---

## Prerequisites

- Builds on: **the repo genesis scaffold** (`main` after the initial `chore: scaffold` commit).
  Nothing else — this is the first session.
- Installed: **[uv](https://docs.astral.sh/uv/)** (that's it; uv fetches Python 3.12 for you).

Check the branch conventions once in [CONTRIBUTING.md](../../CONTRIBUTING.md), then:

```bash
git checkout main && git pull
git checkout -b session/S01-python-oop-revision
```

---

## Step-by-step build

### 1. Create the drill project

```bash
mkdir -p drills/S01-python-oop-revision/panel_warmup drills/S01-python-oop-revision/tests
cd drills/S01-python-oop-revision
```

Create **`pyproject.toml`** (uv reads this; it declares the package + dev tools):

```toml
[project]
name = "panel-warmup"
version = "0.1.0"
description = "S01 drill — an OOP warm-up that sketches The Panel's persona model."
requires-python = ">=3.12"
dependencies = []  # pure standard library — no LLM, no network.

[dependency-groups]
dev = ["ruff>=0.6", "mypy>=1.11", "pytest>=8.0"]

[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[tool.hatch.build.targets.wheel]
packages = ["panel_warmup"]

[tool.ruff]
target-version = "py312"
line-length = 100
src = ["panel_warmup", "tests"]

[tool.ruff.lint]
select = ["E", "F", "I", "B", "UP"]

[tool.mypy]
python_version = "3.12"
strict = true
warn_unused_ignores = true

[tool.pytest.ini_options]
testpaths = ["tests"]
addopts = "-q"
```

```bash
uv sync    # creates .venv and installs ruff, mypy, pytest
```

### 2. The personas (`panel_warmup/personas.py`)

This is the heart of the session: the data objects and the interviewer hierarchy. Notice the
module header docstring naming the session — **every module in this repo has one** (a coding
standard from [CONTRIBUTING.md](../../CONTRIBUTING.md)).

```python
"""Interviewer persona hierarchy and the data objects they exchange.

Introduced: S01 (Python & OOP quick revision I).
"""
from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from enum import StrEnum

MIN_SCORE = 0
MAX_SCORE = 10
PASS_BAR = 6


class Recommendation(StrEnum):
    STRONG_HIRE = "strong_hire"
    HIRE = "hire"
    NO_HIRE = "no_hire"
    STRONG_NO_HIRE = "strong_no_hire"


@dataclass(frozen=True)
class Candidate:
    name: str
    role: str
    answers: dict[str, str] = field(default_factory=dict)

    def answer_for(self, focus: str) -> str:
        return self.answers.get(focus, "")


@dataclass(frozen=True)
class Evaluation:
    interviewer: str
    focus: str
    score: int
    notes: str

    @property
    def passed(self) -> bool:
        return self.score >= PASS_BAR
```

The scoring is a **pure function** (same input → same output), which is what makes the whole
drill testable:

```python
def _clamp(score: int) -> int:
    return max(MIN_SCORE, min(MAX_SCORE, score))


def _score_by_keywords(answer: str, keywords: tuple[str, ...]) -> tuple[int, int]:
    lowered = answer.lower()
    hits = sum(1 for kw in keywords if kw in lowered)
    detail_bonus = 1 if len(answer.strip()) > 60 else 0
    return _clamp(3 + 2 * hits + detail_bonus), hits
```

Now the ABC and its three subclasses. The base class writes `interview()` **once**; every
persona inherits it:

```python
class Interviewer(ABC):
    focus: str
    name: str
    keywords: tuple[str, ...]

    @abstractmethod
    def question(self) -> str: ...

    @abstractmethod
    def evaluate(self, answer: str) -> Evaluation: ...

    def interview(self, candidate: Candidate) -> Evaluation:
        return self.evaluate(candidate.answer_for(self.focus))

    def __repr__(self) -> str:
        return f"{type(self).__name__}(name={self.name!r}, focus={self.focus!r})"


class DSAInterviewer(Interviewer):
    focus = "dsa"
    name = "Ada (DSA)"
    keywords = ("complexity", "time", "space", "hash", "binary", "recursion", "big-o")

    def question(self) -> str:
        return "Find the two numbers in an array that sum to a target. Walk me through complexity."

    def evaluate(self, answer: str) -> Evaluation:
        score, hits = _score_by_keywords(answer, self.keywords)
        return Evaluation(self.name, self.focus, score,
                          f"Mentioned {hits} of {len(self.keywords)} algorithmic signals.")
```

`SystemDesignInterviewer` (focus `"system_design"`) and `BehavioralInterviewer`
(focus `"behavioral"`) follow the **exact same shape** — only their `keywords`, `name`, and
`question()` differ. See the full file in the repo; writing the other two yourself is the point.

### 3. The committee (`panel_warmup/panel.py`)

```python
"""The hiring committee: aggregate interviewer evaluations into one verdict.

Introduced: S01 (Python & OOP quick revision I).
"""
from __future__ import annotations

from panel_warmup.personas import (
    Candidate, Evaluation, Interviewer, Recommendation, Verdict,
)


class HiringCommittee:
    def decide(self, evaluations: list[Evaluation]) -> Verdict:
        if not evaluations:
            raise ValueError("Cannot decide with zero evaluations.")
        average = sum(e.score for e in evaluations) / len(evaluations)
        any_failed = any(not e.passed for e in evaluations)
        recommendation = self._band(average, any_failed)
        return Verdict(recommendation, round(average, 2),
                       self._explain(evaluations, average, recommendation))

    @staticmethod
    def _band(average: float, any_failed: bool) -> Recommendation:
        if average >= 8.5 and not any_failed:
            return Recommendation.STRONG_HIRE
        if average >= 6.0:
            return Recommendation.HIRE
        if average >= 4.0:
            return Recommendation.NO_HIRE
        return Recommendation.STRONG_NO_HIRE
```

The `_band` rule encodes a real-world nuance: **one failing interviewer vetoes a STRONG_HIRE.**
Add a `Verdict` dataclass to `personas.py` and a `run_panel(candidate, interviewers)` helper +
`_explain()` (see the repo for the few remaining lines).

### 4. The runnable demo (`panel_warmup/__main__.py`)

Naming it `__main__.py` lets you run the package directly: `python -m panel_warmup`. It builds
one candidate — strong technically, weak behaviourally — and prints the verdict.

### 5. The tests (`tests/`)

Every behaviour gets a test (a coding standard). Highlights:

```python
def test_interviewer_is_abstract() -> None:
    with pytest.raises(TypeError):
        Interviewer()  # the ABC refuses to be instantiated

def test_single_failure_vetoes_strong_hire() -> None:
    evals = [Evaluation("a", "dsa", 10, ""), Evaluation("b", "sd", 10, ""),
             Evaluation("c", "beh", 5, "")]              # one fail
    assert HiringCommittee().decide(evals).recommendation is Recommendation.HIRE
```

---

## How to run & verify

From `drills/S01-python-oop-revision/`:

```bash
uv run python -m panel_warmup
```

**Expected output (exactly):**

```
=== The Panel (warm-up) — interviewing Priya Sharma for Backend Engineer Intern ===

[Ada (DSA)] Find the two numbers in an array that sum to a target. Walk me through complexity.
[Grace (System Design)] Design a URL shortener. How does it stay fast and available as it scales?
[Alan (Behavioral)] Tell me about a time you disagreed with a teammate. How did it resolve?

--- Committee verdict ---
Average score 7.67 → hire.
  ✅ Ada (DSA): 10/10 — Mentioned 5 of 7 algorithmic signals.
  ✅ Grace (System Design): 10/10 — Covered 7 of 7 design concerns.
  ❌ Alan (Behavioral): 3/10 — Showed 0 of 7 behavioral signals.

Decision: HIRE (avg 7.67/10)
```

**Run the full quality gate** (this is the same gate CI runs — it must be green before your PR):

```bash
uv run ruff format --check .   # formatting
uv run ruff check .            # linting  -> "All checks passed!"
uv run mypy .                  # types    -> "Success: no issues found"
uv run pytest                  # tests    -> "12 passed"
```

---

## What layer this adds to The Panel

**None — this is a throwaway drill.** But it *foreshadows* the flagship on purpose:
`Interviewer` → `DSAInterviewer`/`SystemDesignInterviewer`/`BehavioralInterviewer` and
`HiringCommittee` are the exact roles that become **LLM-powered agents** in S39 and S46. The
lesson to carry forward: *pick a clean interface now (persona asks a question → returns a
structured evaluation) and you can swap the implementation later without breaking callers.*

---

## Exercises

1. **Add a fourth persona** — a `CultureFitInterviewer` (focus `"culture"`). You should only need
   to add one subclass; `run_panel` and the committee shouldn't change. That's the ABC paying off.
2. **Make the committee weighted** — let DSA count double. Change only `HiringCommittee`; keep the
   `decide(evaluations) -> Verdict` signature identical so the tests and demo still call it the
   same way.
3. **Serialize the verdict** — add a `to_dict()` (or use `dataclasses.asdict`) so a `Verdict`
   could be sent over an API. (Foreshadows S15, where Pydantic does this for real.)

---

## Wrap up (the per-session ritual)

```bash
# from repo root, with the gate green:
git add drills/S01-python-oop-revision docs/sessions/S01-python-oop-revision.md README.md
git commit -m "feat(S01): OOP warm-up modelling a mock hiring panel"
# open a PR from the template → review → squash-merge → tag:
#   git tag S01-complete && git push origin main --tags
```
