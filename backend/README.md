# backend — The Panel (FastAPI)

> **Status: skeleton.** The real FastAPI application is built starting in **S15
> (`session/S15-fastapi-backend`)**. This folder exists now only to establish the Python
> tooling and module conventions every backend session will follow.

## Conventions (from CONTRIBUTING.md)

- Python 3.12, managed with **uv**.
- Module boundaries: `app/routers/`, `app/services/`, `app/agents/`, `app/schemas/`, `app/db/`.
- **Pydantic v2** for all I/O; config via **pydantic-settings** (env only).
- Gate: `ruff format` · `ruff check` · `mypy` · `pytest` (see below).

## Setup (once S15 adds real dependencies)

```bash
cd backend
uv sync                 # create .venv and install from pyproject.toml / uv.lock
uv run uvicorn app.main:app --reload   # (from S15)
```

## The quality gate

```bash
uv run ruff format --check .
uv run ruff check .
uv run mypy .
uv run pytest
```

## What each session adds here

| Session | Adds |
|---------|------|
| S15 | FastAPI app, health route, request/response models |
| S16 | LLM-as-a-service gateway (auth, rate limit, streaming) |
| S17 | Postgres persistence (users, sessions, transcripts) |
| S20 | Flagship v1: single interviewer endpoint |
| S26+ | Voice, RAG grounding, agentic interviewer, the full panel |
