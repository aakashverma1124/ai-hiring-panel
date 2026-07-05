# frontend — The Panel (Next.js 14)

> **Status: placeholder.** The Next.js app is scaffolded in **S18
> (`session/S18-nextjs-frontend`)**. This folder documents the conventions it will follow.

## Stack

- **Next.js 14** (App Router), **React**, **TypeScript** (`strict` on), **Tailwind CSS**.

## Conventions (from CONTRIBUTING.md)

- **No `any`.** ESLint + Prettier clean.
- **Server components by default**; add `"use client"` only where interactivity requires it.
- A single **typed API client** talks to the FastAPI backend — no ad-hoc `fetch` in components.
- Backend base URL comes from `NEXT_PUBLIC_API_BASE_URL` (see `.env.example`).

## Setup (from S18)

```bash
cd frontend
npm install
npm run dev        # http://localhost:3000
```

## What each session adds here

| Session | Adds |
|---------|------|
| S18 | Next.js app, typed API client, first page hitting the backend |
| S20 | Flagship v1 interview UI (ask → answer → transcript) |
| S26 | Voice capture / playback |
| S46 | Panel view: per-interviewer scores + committee verdict |
| S47–S50 | UX polish, custom personas & companies |
