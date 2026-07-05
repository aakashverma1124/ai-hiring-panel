# Contributing & Conventions

This is a teaching monorepo. The **git history is part of the lesson**: a clean, walkable
history where every tag is a working checkpoint is as important as the code itself. These rules
are enforced from **Session 1** and never relax. Read them once; they explain every ritual you
will repeat 54 times.

---

## 1. Branching model

**Trunk:** `main` is always in a working, deployable state. **No direct commits to `main`** (the
single exception is the very first genesis/scaffold commit that creates the repo). All work lands
via pull requests.

**The core rule:** **one session = one branch = one PR = one squash-merge = one tag.**

### Branch naming

| Kind | Pattern | Example |
|------|---------|---------|
| Any numbered session (foundation *or* flagship) | `session/S<NN>-<kebab-slug>` | `session/S15-fastapi-backend` |
| Fine-tuning theory session | `session/SFT-<kebab-slug>` | `session/SFT-fine-tuning-theory` |

> **Why one `session/` spine for everything?** Because "walk the tags in order" must work
> uniformly across all 54 sessions. Foundation *drill deliverables* still live under
> `drills/drill-01-*` / `drills/drill-02-*` as folders, but they are built on their normal
> `session/S08-*` and `session/S14-*` branches. If you prefer the `drill/D<NN>-<slug>` alias for
> a pure drill branch, that is accepted — but the **tag** is always `S<NN>-complete`.

### Branch source

- **Every flagship session branches from the latest `main`** — so it builds on *all* prior merged
  sessions. This is what makes The Panel's layers **additive**.
- **Drills also branch from `main`**, but they never depend on each other. A drill is a
  self-contained folder under `/drills`.

---

## 2. Commits — Conventional Commits

Format: `type(scope): summary`

**Types:** `feat`, `fix`, `docs`, `chore`, `refactor`, `test`, `perf`, `ci`, `build`.

**Scope** by session where useful:

```
feat(S20): add single-persona interviewer endpoint
docs(S01): add Session 1 build guide
test(S15): cover health-check route
chore(S17): add postgres service to docker-compose
```

Keep commits small and focused. The summary is imperative and lowercase ("add", not "added").

---

## 3. Pull requests

Every session ships as a PR into `main`, filled from
[`.github/pull_request_template.md`](./.github/pull_request_template.md). The PR must state:

- **What this session builds.**
- **What layer it adds to The Panel** (flagship sessions).
- **How to run / test it** (exact commands).
- A checklist mirroring the Definition of Done below.

### Definition of Done

A session PR **cannot merge** until **all** of these are true:

1. ✅ Code for the session's deliverable **works and runs**.
2. ✅ `docs/sessions/S<NN>-*.md` is written as a **complete, standalone build guide** — a student
   reading only that file can reproduce the session from the previous session's state.
3. ✅ The root `README.md` index row for the session is **linked / checked off**.
4. ✅ **Tests pass** for any new backend logic; **linters/formatters pass** (`ruff`, `mypy`,
   ESLint/Prettier as applicable).
5. ✅ The PR description is **filled from the template**.

### Merge & tag ritual

```bash
# after approval — squash-merge into main, then:
git checkout main && git pull
git tag S15-complete            # tag = repo state at the end of that session
git push origin main --tags
```

Squash-merge keeps one commit per session on `main`. The tag makes every session a checkout-able
checkpoint.

---

## 4. Coding standards

### Python (backend + drills)

- **Type hints everywhere.** `mypy` must be clean.
- **Pydantic v2 models for all I/O.** Config via `pydantic-settings` from env — **never** hardcode
  secrets.
- **`ruff`** for lint **and** format. No lint errors on merge.
- **No bare `except`.** Catch specific exceptions.
- **Clear module boundaries** in the backend: `routers/`, `services/`, `agents/`, `schemas/`,
  `db/`.
- **`pytest`** for tests. **Every backend feature ships with at least one test.**
- Prefer **small, single-responsibility functions**.

Run the full Python gate locally before opening a PR:

```bash
uv run ruff format --check .
uv run ruff check .
uv run mypy .
uv run pytest
```

### TypeScript / Next.js (frontend)

- **`strict` mode on.** **No `any`.**
- **ESLint + Prettier** clean.
- **Typed API client** — no untyped `fetch` sprinkled through components.
- **Server components by default**; add `"use client"` only where interactivity requires it.

### General

- **Every module has a header docstring** saying what it does **and which session introduced it**.
  Example:

  ```python
  """Interviewer persona hierarchy.

  Introduced: S01 (Python & OOP quick revision I).
  Foreshadows the persona model that becomes The Panel's agents in S39/S46.
  """
  ```

- **`.env.example` is always current.** If you add an env key, document it there in the same PR.
- **Meaningful names over comments.** Comment the *why*, not the *what*.
- **Secrets never committed.** `.gitignore` covers `.env`; document required keys in `.env.example`.

---

## 5. The per-session ritual (what you repeat 54 times)

```bash
git checkout main && git pull
git checkout -b session/S<NN>-<slug>     # branch from latest main
# ... build the deliverable ...
# ... write docs/sessions/S<NN>-*.md ...
# ... update the README index row ...
# ... add tests; run the lint/type/test gate ...
git commit -m "feat(S<NN>): <what you built>"
# open a PR from the template → review → squash-merge → tag S<NN>-complete
```
