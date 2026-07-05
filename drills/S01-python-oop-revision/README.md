# S01 — Python & OOP Quick Revision I (`panel_warmup`)

A throwaway Foundation Drill. It revises core Python **object-oriented programming** by modelling a
mock hiring panel in plain Python — **no LLM, no network**. This is deliberately the seed of the
flagship's persona model (which becomes real AI agents in S39/S46).

> Full teaching walkthrough: [`docs/sessions/S01-python-oop-revision.md`](../../docs/sessions/S01-python-oop-revision.md)

## Run it

```bash
cd drills/S01-python-oop-revision
uv sync
uv run python -m panel_warmup
```

Expected output:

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

## The quality gate

```bash
uv run ruff format --check .
uv run ruff check .
uv run mypy .
uv run pytest
```

## What's inside

| File | OOP concept |
|------|-------------|
| `panel_warmup/personas.py` | `dataclass`, `StrEnum`, abstract base class (`ABC`), inheritance, `property`, `__repr__` |
| `panel_warmup/panel.py` | composition + a class with deterministic decision logic |
| `panel_warmup/__main__.py` | wiring the objects together end-to-end |
| `tests/` | `pytest` — behaviour of the personas and the committee |
