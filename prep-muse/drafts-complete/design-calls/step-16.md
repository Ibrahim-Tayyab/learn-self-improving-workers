# Step 16 design-call draft — Resilience and production

> **DRAFT FOR CARLO APPROVE/EDIT — prepared by Muse 2026-12-30. NOT graded work, NOT evidence.**
> No run, trace, score, eval, screenshot, defence recording, account, or spend is claimed.
> Carlo: approve, edit in your own words, or reject each choice BEFORE building that step.
> Commit the approved design call in the fork step NOTES.md before the code that builds it.
> Reflection drafts must be rewritten after the real build/run — do not submit them as-is.

## Upstream question
what the worker does on each fault

## Options weighed (draft)
- **Option A:** Retry everything the same way
- **Option B:** Fault table: transient -> backoff retry; validation -> exception; budget -> stop+record; tenant/approval -> refuse; unknown -> hold for human

## Draft choice for Carlo to approve/edit
**B**

## Why (draft reasoning — Carlo rewrite in own words)
Different faults need different behaviour; uniform retry causes duplicates and cost.

## Rejected option and why
A rejected.

## What evidence would change this
Add fault rows from real traces, each with a drill/test.

## Edge case to answer in defence / tests
Connector down mid-action — outbox/ledger must show exactly what happened.

## Carlo approval
- [ ] Approve as-is  - [ ] Approve with edits (write them)  - [ ] Reject — my choice: ____
- Carlo edits / own-words version: ____
- Commit in fork as `step-16: design call` BEFORE code: [ ]  Date: ____
