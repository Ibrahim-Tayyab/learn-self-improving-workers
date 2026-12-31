# Step 07 design-call draft — Schedules, webhooks and loops

> **DRAFT — Muse prep, not a completed step; no run, score, interview or result is claimed here.**

## Upstream question
how duplicates are caught and how often the outer loop retries

## Options weighed (draft)
- **Option A:** Trust sender; retry outer loop frequently
- **Option B:** Idempotency/dedupe key from verified event, stored before work; outer loop retries with backoff and a cap

## Draft choice for Mohammed Ibrahim Memon to approve/edit
**B**

## Why (draft reasoning — Mohammed Ibrahim Memon rewrite in own words)
Webhooks repeat; dedupe before work prevents double processing and double settle.

## Rejected option and why
A rejected: duplicate delivery is normal, not an exception.

## What evidence would change this
Tune retry interval from real failure traces, not guesses.

## Edge case to answer in defence / tests
Same webhook arrives twice at once — race condition handling.

## Mohammed Ibrahim Memon approval
- [ ] Approve as-is  - [ ] Approve with edits (write them)  - [ ] Reject — my choice: ____
- Mohammed Ibrahim Memon edits / own-words version: ____
- Commit in fork as `step-07: design call` BEFORE code: [ ]  Date: ____
