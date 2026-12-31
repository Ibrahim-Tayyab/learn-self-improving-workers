# Step 16 design-call draft — Resilience and production

> **DRAFT — Muse prep, not a completed step; no run, score, interview or result is claimed here.**

## Upstream question
what the worker does on each fault

## Options weighed (draft)
- **Option A:** Retry everything the same way
- **Option B:** Fault table: transient -> backoff retry; validation -> exception; budget -> stop+record; tenant/approval -> refuse; unknown -> hold for human

## Draft choice for Mohammed Ibrahim Memon to approve/edit
**B**

## Why (draft reasoning — Mohammed Ibrahim Memon rewrite in own words)
Different faults need different behaviour; uniform retry causes duplicates and cost.

## Rejected option and why
A rejected.

## What evidence would change this
Add fault rows from real traces, each with a drill/test.

## Edge case to answer in defence / tests
Connector down mid-action — outbox/ledger must show exactly what happened.

## Mohammed Ibrahim Memon approval
- [ ] Approve as-is  - [ ] Approve with edits (write them)  - [ ] Reject — my choice: ____
- Mohammed Ibrahim Memon edits / own-words version: ____
- Commit in fork as `step-16: design call` BEFORE code: [ ]  Date: ____
