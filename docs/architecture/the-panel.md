# The Panel — Living Architecture

> This is the **destination**. You will not build all of this at once — you'll add one
> **permanent layer** per flagship session (S15 → S54). This document grows with the product;
> read it now to see where every session is heading, and re-read it as layers land.

**The one-line pitch:** *A candidate is interviewed by a committee of AI agents — each with a
distinct persona — who then debate a hire / no-hire verdict and explain their reasoning.*

---

## 1. The mental model (an analogy)

Think of a real on-site hiring loop at a tech company:

- A **DSA interviewer** grills you on data structures & algorithms.
- A **system-design interviewer** probes how you'd architect something at scale.
- A **behavioral / HR interviewer** digs into teamwork, ownership, communication.
- Afterwards, they all sit in a **debrief room** and a **hiring committee** weighs the signals,
  argues, and lands on a decision — *with written justification*.

**The Panel** is that loop, staffed by AI agents. Each interviewer is an agent with its own
persona, rubric, and memory. The **committee agent** reads every transcript and score, then runs
a structured debate to a final verdict.

---

## 2. Target system diagram (end state, ~S46)

```
                         ┌───────────────────────────────┐
                         │        Frontend (Next.js)     │   S18
                         │  chat UI · voice · verdict view│
                         └───────────────┬───────────────┘
                                         │ typed API client (HTTPS)
                                         ▼
              ┌────────────────────────────────────────────────────┐
              │                 Backend (FastAPI)                   │  S15
              │                                                     │
              │  routers/ ── schemas/ ── services/ ── agents/ ── db/│
              │     │                       │           │       │  │
              │     │            ┌──────────┘           │       │  │
              │     ▼            ▼                      ▼       ▼  │
              │  ┌─────────┐ ┌──────────────┐   ┌────────────┐ ┌──┴─────┐
              │  │ LLM     │ │ Voice layer  │   │  Agent      │ │Postgres│ S17
              │  │ gateway │ │ STT / TTS    │   │  runtime    │ │users · │
              │  │ (S16)   │ │ (S26, open   │   │ (LangGraph, │ │sessions│
              │  │ frontier│ │  models)     │   │  S38+)      │ │transcr.│
              │  │ + open  │ └──────────────┘   └─────┬──────┘ └────────┘
              │  └────┬────┘                          │
              │       │                               │ retrieves grounded Qs
              │       │                               ▼
              │       │                    ┌────────────────────┐
              │       │                    │  RAG / Chroma       │  S28/S32
              │       │                    │  company question   │
              │       │                    │  bank + rubrics     │
              │       │                    └────────────────────┘
              └───────┼─────────────────────────────────────────────┘
                      ▼
        ┌───────────────────────────────┐
        │  Observability (LangSmith)    │  S52   ← traces every agent step
        └───────────────────────────────┘
```

---

## 3. The agents (end state)

| Agent | Persona / job | Introduced |
|-------|---------------|------------|
| **DSA Interviewer** | Asks algorithmic questions, probes complexity & edge cases | scripted S20 → agentic S39 → panel member S46 |
| **System-Design Interviewer** | Explores architecture, trade-offs, scale | S46 |
| **Behavioral / HR Interviewer** | Teamwork, ownership, communication signals | S46 |
| **Hiring Committee** | Reads all transcripts + scores, runs a debate, writes the verdict | S46 |

Each interviewer produces a **structured evaluation** (scores per rubric dimension + evidence
quotes from the transcript). The committee consumes those, not raw chat.

---

## 4. How the layers stack (the additive story)

Every flagship session adds a layer and **removes nothing**:

1. **Backbone (S15–S19):** FastAPI backend, an LLM-as-a-service gateway, Postgres persistence, a
   Next.js frontend, and deployment + CI.
2. **v1 (S20):** one interviewer persona asks one fixed DSA question over **text**, logs the
   transcript to Postgres, and is **deployed**. This is a real product on day one of the flagship.
3. **Voice layer (S26):** candidates **speak** their answers; open-source STT/TTS convert to/from
   text. The interview loop is unchanged — voice is an I/O layer around it.
4. **Grounding layer (S32):** questions are no longer hardcoded — they're **retrieved (RAG)** from
   a company-specific question bank in **Chroma**, with rubrics.
5. **Agentic interviewer (S39):** the scripted interviewer becomes an **agent** that decides
   follow-ups, probes weak areas, and writes structured feedback (LangGraph).
6. **The full panel (S46):** add the System-Design and Behavioral interviewers plus the
   **Hiring Committee** agent that **debates a final verdict**. Now it's genuinely multi-agent.
7. **Production (S45, S52, S53):** human-in-the-loop approval, cost caps, guardrails, tracing, and
   security hardening wrap the whole system.

---

## 5. Data model (first pass — solidifies in S17)

```
User        ─┐
             ├─< InterviewSession >─┬─< Turn >           (question / answer exchanges)
Candidate   ─┘                      ├─< Evaluation >     (per-interviewer structured score)
                                    └── Verdict          (committee decision + rationale)
```

- **Turn** = one question + the candidate's answer + timing.
- **Evaluation** = one interviewer's rubric scores + evidence for one session.
- **Verdict** = the committee's hire/no-hire + confidence + written debate summary.

---

## 6. Key design decisions (and where they're made)

| Decision | Choice | Where |
|----------|--------|-------|
| Agent framework | **LangGraph** primary; CrewAI/AutoGen conceptual only | S37 |
| Vector DB | **Chroma** (local, simple) | S28 |
| DB | SQLite early → **Postgres** from S17 | S17 |
| Open models | **Ollama** + HuggingFace `transformers` | S22 |
| Structured outputs | **Pydantic v2** schemas for every agent output | from S07/S15 |
| Observability | **LangSmith-style** tracing | S52 |

---

## 7. Foreshadowing in the drills

Even the throwaway drills point here:

- **S01** models `Interviewer` and persona subclasses in plain Python OOP — the seed of the agent
  personas above.
- Prompting, tool-calling, vision, and audio drills (S06–S14) each rehearse a primitive that the
  flagship later depends on.

*This document is versioned with the code. When a layer lands, update the relevant section and the
diagram so the architecture always reflects `main`.*
