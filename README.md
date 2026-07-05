# ai-hiring-panel — An 18-Week LLM Engineering Course, Built as Code

> **The code *is* the course.** Clone this repo, walk the git tags in order (or read
> `docs/sessions/` in order), and you can reproduce the entire 54-session curriculum on
> your own machine — from "what is a token" to a deployed, multi-agent AI hiring committee.

This is a **teaching monorepo** for 3rd/4th-year B.Tech students. It has two parts:

1. **Foundation Drills (Weeks 1–4, S1–S14)** — small, self-contained skill exercises. Each
   drill teaches **one** primitive (prompting, tool calling, vision, audio). They are
   intentionally throwaway and do **not** depend on each other. They live in [`/drills`](./drills).

2. **The Flagship Build (Weeks 5–17, S15–S54)** — **"The AI Hiring Panel"**, a multi-agent AI
   hiring committee. Several AI agents with distinct personas — a **DSA interviewer**, a
   **system-design interviewer**, a **behavioral/HR interviewer**, and a **hiring-committee
   agent** — interview a real candidate and then **debate a hire / no-hire verdict** with
   reasoning. This is **one product**, built as **permanent, additive layers** across every
   phase. Nothing here is thrown away. It lives in [`/backend`](./backend) + [`/frontend`](./frontend).

See the destination on day one: **[docs/architecture/the-panel.md](./docs/architecture/the-panel.md)**.

---

## How to use this repo

There are two equally valid ways to learn from this repo:

**A) Walk the tags (reproduce the build).** Every session is squash-merged to `main` and
tagged `S<NN>-complete`. Checking out a tag = the exact repo state at the end of that session.

```bash
git clone <this-repo> && cd ai-hiring-panel
git tag --list 'S*'          # see every session checkpoint
git checkout S01-complete    # the repo exactly as it was after Session 1
# ...read, run, then move to the next tag
git checkout S02-complete
```

**B) Read the session docs (follow along by typing).** Each session has a **standalone build
guide** in [`docs/sessions/`](./docs/sessions). Read `S01-*.md`, type the code, run it, verify,
then move to `S02-*.md`. Each doc assumes only the *previous* session's state.

> New here? Start with **[docs/sessions/S01-python-oop-revision.md](./docs/sessions/S01-python-oop-revision.md)**.

---

## Global setup

You do **not** need everything below on day one — install tools as the sessions call for them.

| Tool | Used for | First needed | Install |
|------|----------|--------------|---------|
| **[uv](https://docs.astral.sh/uv/)** | Python 3.12 packaging & runs | S01 | `curl -LsSf https://astral.sh/uv/install.sh \| sh` |
| **Python 3.12** | backend + drills | S01 | uv can manage it: `uv python install 3.12` |
| **Node 20 + npm** | Next.js frontend | S18 | [nodejs.org](https://nodejs.org) or `nvm install 20` |
| **Docker + Compose** | local Postgres / Chroma | S17 | [docker.com](https://www.docker.com/) |
| **Ollama** | local open-source models | S22 | [ollama.com](https://ollama.com) |

**Environment variables:** copy `.env.example` → `.env` and fill in only the keys the current
session needs. Never commit `.env` (it is git-ignored). Required keys are documented inline in
[`.env.example`](./.env.example).

```bash
cp .env.example .env    # then edit
```

**Contributing / conventions:** branching, commits, PRs, and coding standards are in
**[CONTRIBUTING.md](./CONTRIBUTING.md)**. Every session follows the same ritual:
`branch → build → session doc → PR → squash-merge → tag`.

---

## The 54-Session Plan

Legend — **What it adds to The Panel**: 🧩 = permanent flagship layer, 🧪 = throwaway drill
(not part of the flagship), 📖 = docs/theory only.

### Phase 1 — Foundations (S1–S7)

| # | Phase | Title | Branch | What it adds to The Panel | Docs |
|---|-------|-------|--------|---------------------------|------|
| S1 ✅ | 1 | Python & OOP quick revision I | `session/S01-python-oop-revision` | 🧪 Drill — OOP warm-up (sketches the persona model) | [S01](./docs/sessions/S01-python-oop-revision.md) |
| S2 | 1 | Python & OOP revision II + Streamlit hello-world | `session/S02-python-oop-streamlit` | 🧪 Drill | _tbd_ |
| S3 | 1 | How LLMs work (tokens, embeddings, context windows) | `session/S03-how-llms-work` | 🧪 Drill | _tbd_ |
| S4 | 1 | Tour of frontier models | `session/S04-frontier-models-tour` | 🧪 Drill | _tbd_ |
| S5 | 1 | API basics (calling, streaming, cost tracking) | `session/S05-api-basics` | 🧪 Drill | _tbd_ |
| S6 | 1 | Prompt Engineering I (zero/few-shot, roles, system prompts) | `session/S06-prompt-engineering-i` | 🧪 Drill | _tbd_ |
| S7 | 1 | Prompt Engineering II (CoT, structured output, JSON, tool schemas) | `session/S07-prompt-engineering-ii` | 🧪 Drill | _tbd_ |

### Phase 2 — Drills & Interaction Primitives (S8–S14)

| # | Phase | Title | Branch | What it adds to The Panel | Docs |
|---|-------|-------|--------|---------------------------|------|
| S8 | 2 | **DRILL 1: Company Intel Bot** (scrape site → brochure) | `session/S08-drill1-company-intel-bot` | 🧪 Drill deliverable (`drills/drill-01-*`) | _tbd_ |
| S9 | 2 | Conversation state & memory | `session/S09-conversation-state-memory` | 🧪 Drill | _tbd_ |
| S10 | 2 | UI prototyping with Streamlit/Gradio | `session/S10-ui-prototyping` | 🧪 Drill | _tbd_ |
| S11 | 2 | Multimodal I — vision | `session/S11-multimodal-vision` | 🧪 Drill | _tbd_ |
| S12 | 2 | Multimodal II — audio (STT/TTS) | `session/S12-multimodal-audio` | 🧪 Drill | _tbd_ |
| S13 | 2 | Tool calling in practice | `session/S13-tool-calling` | 🧪 Drill | _tbd_ |
| S14 | 2 | **DRILL 2: Doubt-Solver** (photo + spoken Q → spoken A) | `session/S14-drill2-doubt-solver` | 🧪 Drill deliverable (`drills/drill-02-*`) | _tbd_ |

### Phase 3 — The Panel: Backend, DB, Frontend, Deploy, v1 (S15–S20)

| # | Phase | Title | Branch | What it adds to The Panel | Docs |
|---|-------|-------|--------|---------------------------|------|
| S15 | 3 | Backend basics: FastAPI, REST, request/response models | `session/S15-fastapi-backend` | 🧩 The backend skeleton (`/backend`) | _tbd_ |
| S16 | 3 | Wrapping an LLM as a service (auth, rate limiting, streaming) | `session/S16-llm-as-a-service` | 🧩 LLM gateway service | _tbd_ |
| S17 | 3 | Databases: Postgres — users, sessions, transcripts | `session/S17-postgres-persistence` | 🧩 Persistence layer (Postgres) | _tbd_ |
| S18 | 3 | Frontend basics: Next.js/React ↔ FastAPI | `session/S18-nextjs-frontend` | 🧩 The web UI (`/frontend`) | _tbd_ |
| S19 | 3 | Deployment (Render/Railway, env, basic CI) | `session/S19-deployment-ci` | 🧩 Deployed & CI-checked | _tbd_ |
| S20 | 3 | **FLAGSHIP v1** — one persona, one DSA question via text, logged, deployed | `session/S20-flagship-v1` | 🧩 **v1: a real, deployed single-interviewer** | _tbd_ |

### Phase 4 — Open Models & Voice (S21–S26)

| # | Phase | Title | Branch | What it adds to The Panel | Docs |
|---|-------|-------|--------|---------------------------|------|
| S21 | 4 | HuggingFace ecosystem | `session/S21-huggingface-ecosystem` | 🧪 Drill (feeds S26) | _tbd_ |
| S22 | 4 | Running open models (Ollama) | `session/S22-ollama-open-models` | 🧪 Drill (feeds S26) | _tbd_ |
| S23 | 4 | Embeddings deep-dive | `session/S23-embeddings-deep-dive` | 🧪 Drill (feeds S27+) | _tbd_ |
| S24 | 4 | Speech tasks (Whisper STT, open TTS) | `session/S24-speech-tasks` | 🧪 Drill (feeds S26) | _tbd_ |
| S25 | 4 | Classification / OCR where relevant | `session/S25-classification-ocr` | 🧪 Drill | _tbd_ |
| S26 | 4 | **FLAGSHIP: Voice Layer** — candidates speak answers via open models | `session/S26-flagship-voice-layer` | 🧩 **Voice layer** on The Panel | _tbd_ |

### Phase 5 — RAG & Grounding (S27–S32)

| # | Phase | Title | Branch | What it adds to The Panel | Docs |
|---|-------|-------|--------|---------------------------|------|
| S27 | 5 | RAG fundamentals | `session/S27-rag-fundamentals` | 🧪 Drill (feeds S32) | _tbd_ |
| S28 | 5 | Vector databases (Chroma) | `session/S28-vector-databases-chroma` | 🧪 Drill (feeds S32) | _tbd_ |
| S29 | 5 | Chunking & indexing strategies | `session/S29-chunking-indexing` | 🧪 Drill (feeds S32) | _tbd_ |
| S30 | 5 | Advanced RAG (hybrid search, re-ranking, query rewriting) | `session/S30-advanced-rag` | 🧪 Drill (feeds S32) | _tbd_ |
| S31 | 5 | Evaluating RAG | `session/S31-evaluating-rag` | 🧪 Drill (feeds S32) | _tbd_ |
| S32 | 5 | **FLAGSHIP: Grounding Layer** — questions grounded in a company question bank | `session/S32-flagship-grounding-layer` | 🧩 **RAG grounding layer** on The Panel | _tbd_ |

### Phase 6 — Single Agents (S33–S39)

| # | Phase | Title | Branch | What it adds to The Panel | Docs |
|---|-------|-------|--------|---------------------------|------|
| S33 | 6 | What makes something an agent (agentic loop, ReAct) | `session/S33-what-is-an-agent` | 🧪 Drill (feeds S39) | _tbd_ |
| S34 | 6 | Build an agent from scratch (raw API, no framework) | `session/S34-agent-from-scratch` | 🧪 Drill (feeds S39) | _tbd_ |
| S35 | 6 | Agent memory (short/long-term, summarization) | `session/S35-agent-memory` | 🧪 Drill (feeds S39) | _tbd_ |
| S36 | 6 | Planning & reflection (self-critique, task decomposition) | `session/S36-planning-reflection` | 🧪 Drill (feeds S39) | _tbd_ |
| S37 | 6 | Framework decision: LangGraph primary; CrewAI/AutoGen conceptual | `session/S37-framework-decision-langgraph` | 📖 Decision doc | _tbd_ |
| S38 | 6 | Building with LangGraph | `session/S38-building-with-langgraph` | 🧪 Drill (feeds S39) | _tbd_ |
| S39 | 6 | **FLAGSHIP: Adaptive Interviewer Agent** — follow-ups, probes, structured feedback | `session/S39-flagship-adaptive-interviewer` | 🧩 **Agentic interviewer** replaces the scripted one | _tbd_ |

### Phase 7 — Multi-Agent & The Full Panel (S40–S46)

| # | Phase | Title | Branch | What it adds to The Panel | Docs |
|---|-------|-------|--------|---------------------------|------|
| S40 | 7 | Why multi-agent (orchestrator-worker, hierarchical, peer-to-peer) | `session/S40-why-multi-agent` | 📖 Concepts (feeds S46) | _tbd_ |
| S41 | 7 | Agent communication (shared state vs message passing) | `session/S41-agent-communication` | 🧪 Drill (feeds S46) | _tbd_ |
| S42 | 7 | Framework tour (conceptual comparison, no new build) | `session/S42-framework-tour` | 📖 Concepts | _tbd_ |
| S43 | 7 | Building a pipeline I (roles, task routing) | `session/S43-pipeline-i` | 🧩 Orchestration scaffold | _tbd_ |
| S44 | 7 | Building a pipeline II (coordination, error handling, retries) | `session/S44-pipeline-ii` | 🧩 Robust orchestration | _tbd_ |
| S45 | 7 | Human-in-the-loop & guardrails (approval, cost caps, anti-jailbreak) | `session/S45-human-in-the-loop-guardrails` | 🧩 Guardrails layer | _tbd_ |
| S46 | 7 | **FLAGSHIP: The Full Panel** — DSA + SysDesign + Behavioral + Committee debate | `session/S46-flagship-full-panel` | 🧩 **The complete multi-agent panel** | _tbd_ |

### Phase 8 — Fine-tuning & Capstone (S-FT, S47–S51)

| # | Phase | Title | Branch | What it adds to The Panel | Docs |
|---|-------|-------|--------|---------------------------|------|
| S-FT | 8 | Fine-tuning — **THEORY ONLY** (LoRA/QLoRA, FT vs RAG vs prompting) | `session/SFT-fine-tuning-theory` | 📖 Theory doc (ties back to The Panel) | _tbd_ |
| S47 | 8 | Capstone polish — UI | `session/S47-capstone-ui-polish` | 🧩 UX polish | _tbd_ |
| S48 | 8 | Capstone polish — edge cases | `session/S48-capstone-edge-cases` | 🧩 Robustness | _tbd_ |
| S49 | 8 | Capstone polish — custom personas | `session/S49-capstone-custom-personas` | 🧩 Configurable personas | _tbd_ |
| S50 | 8 | Capstone polish — custom companies | `session/S50-capstone-custom-companies` | 🧩 Multi-company support | _tbd_ |
| S51 | 8 | Demo Day (docs only — presentation guide) | `session/S51-demo-day` | 📖 Presentation guide | _tbd_ |

### Phase 9 — Production: Observability & Security (S52–S53)

| # | Phase | Title | Branch | What it adds to The Panel | Docs |
|---|-------|-------|--------|---------------------------|------|
| S52 | 9 | LLM observability (LangSmith tracing on The Panel) | `session/S52-observability-langsmith` | 🧩 Tracing/observability | _tbd_ |
| S53 | 9 | Security & guardrails (production-grade) | `session/S53-security-guardrails` | 🧩 Production hardening | _tbd_ |

### Phase 10 — Career (S54)

| # | Phase | Title | Branch | What it adds to The Panel | Docs |
|---|-------|-------|--------|---------------------------|------|
| S54 | 10 | Career session (portfolio, GitHub presentation) | `session/S54-career-portfolio` | 📖 Docs only | _tbd_ |

> As each session is built, its **Docs** cell links to the real guide and its row is
> considered "checked off" per the [Definition of Done](./CONTRIBUTING.md#definition-of-done).

---

## Repository layout

```
ai-hiring-panel/
├── README.md                     # ← you are here (master index)
├── CONTRIBUTING.md               # branching, commits, PRs, coding standards
├── docs/
│   ├── sessions/                 # one standalone build guide per session
│   └── architecture/the-panel.md # living architecture of the flagship
├── drills/                       # Foundation Drills (throwaway, independent)
├── backend/                      # The Panel — FastAPI (fills in from S15)
├── frontend/                     # The Panel — Next.js (fills in from S18)
├── infra/docker-compose.yml      # local Postgres / Chroma
├── .github/                      # PR template + CI
├── .env.example                  # required env keys, documented inline
└── .python-version / .tool-versions
```

## License

Educational use. Add a license before any public release.
