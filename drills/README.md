# Foundation Drills (S1–S14)

Small, **self-contained** skill exercises. Each drill teaches **one** primitive and is
**intentionally throwaway** — drills do **not** depend on each other and are **not** part of The
Panel (the flagship product lives in [`/backend`](../backend) + [`/frontend`](../frontend)).

## Layout

- `drills/S<NN>-<slug>/` — the exercise for a foundation session.
- `drills/drill-01-company-intel-bot/` — **DRILL 1** deliverable (built in S8).
- `drills/drill-02-doubt-solver/` — **DRILL 2** deliverable (built in S14).

Each drill folder is its own **uv** project (`pyproject.toml`) with its own README, so you can
`cd` into any drill and run it in isolation.

## How to run any drill

```bash
cd drills/S01-python-oop-revision
uv sync
uv run <the-command-in-that-drill's-README>
```

## The drills

| Session | Drill | Teaches |
|---------|-------|---------|
| S1 | `S01-python-oop-revision` | Python & OOP (classes, ABCs, dataclasses, enums, type hints) |
| S2 | Python II + Streamlit | more OOP + first Streamlit app |
| S3–S7 | LLM basics, APIs, prompting | tokens/embeddings, frontier models, API calls, prompt engineering |
| S8 | **DRILL 1: Company Intel Bot** | scrape a site → formatted brochure |
| S9–S13 | memory, UI, vision, audio, tools | interaction primitives |
| S14 | **DRILL 2: Doubt-Solver** | photo + spoken question → spoken answer |
