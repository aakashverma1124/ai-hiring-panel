<!--
  One session = one PR. Fill every section. Do not merge until the
  Definition of Done checklist is fully ticked (see CONTRIBUTING.md).
-->

## Session

**Session:** S<NN> — <title>
**Branch:** `session/S<NN>-<slug>`
**Builds on tag:** `S<NN-1>-complete`  <!-- previous session's checkpoint -->

## What this session builds

<!-- 1–3 sentences. The concrete deliverable a student ends up with. -->

## What layer this adds to The Panel

<!-- Flagship sessions only. Which permanent, additive layer does this add? -->
<!-- Drills / theory sessions: write "N/A — throwaway drill" or "N/A — docs only". -->

## How to run / test it

```bash
# exact commands a reviewer can copy-paste to run and verify
```

**Expected output:**

<!-- What success looks like. -->

## Definition of Done

- [ ] Code for the session's deliverable **works and runs**
- [ ] `docs/sessions/S<NN>-*.md` is a **complete standalone build guide**
- [ ] Root `README.md` index row for this session is **linked / checked off**
- [ ] **Tests pass** for new backend logic; **linters/formatters pass** (`ruff`, `mypy`, ESLint/Prettier as applicable)
- [ ] This PR description is filled from the template

## Notes for reviewer

<!-- Anything worth flagging: trade-offs, follow-ups, known gaps. -->
