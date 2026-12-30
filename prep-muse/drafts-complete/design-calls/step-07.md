# Step 07 design-call draft — Schedules, webhooks and loops

> **DRAFT FOR CARLO APPROVE/EDIT — prepared by Muse 2026-12-30. NOT graded work, NOT evidence.**
> No run, trace, score, eval, screenshot, defence recording, account, or spend is claimed.
> Carlo: approve, edit in your own words, or reject each choice BEFORE building that step.
> Commit the approved design call in the fork step NOTES.md before the code that builds it.
> Reflection drafts must be rewritten after the real build/run — do not submit them as-is.

## Upstream question
how duplicates are caught and how often the outer loop retries

## Options weighed (draft)
- **Option A:** Trust sender; retry outer loop frequently
- **Option B:** Idempotency/dedupe key from verified event, stored before work; outer loop retries with backoff and a cap

## Draft choice for Carlo to approve/edit
**B**

## Why (draft reasoning — Carlo rewrite in own words)
Webhooks repeat; dedupe before work prevents double processing and double settle.

## Rejected option and why
A rejected: duplicate delivery is normal, not an exception.

## What evidence would change this
Tune retry interval from real failure traces, not guesses.

## Edge case to answer in defence / tests
Same webhook arrives twice at once — race condition handling.

## Carlo approval
- [ ] Approve as-is  - [ ] Approve with edits (write them)  - [ ] Reject — my choice: ____
- Carlo edits / own-words version: ____
- Commit in fork as `step-07: design call` BEFORE code: [ ]  Date: ____
