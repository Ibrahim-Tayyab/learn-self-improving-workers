# Step 12 design-call draft — Action layer

> **DRAFT — Muse prep, not a completed step; no run, score, interview or result is claimed here.**

## Upstream question
which actions need a person's approval

## Options weighed (draft)
- **Option A:** Approve only large amounts
- **Option B:** All governed actions (settle/pay/approve/credit) need approval row + idempotency key; worker never approves own action

## Draft choice for Mohammed Ibrahim Memon to approve/edit
**B**

## Why (draft reasoning — Mohammed Ibrahim Memon rewrite in own words)
No-double-settle and human accountability are gates; amount threshold can be a later tier decision.

## Rejected option and why
A rejected for now: small wrong payments still wrong, threshold gaming.

## What evidence would change this
Tier by amount only after step 19 promotion evidence.

## Edge case to answer in defence / tests
Replayed approval / double click — idempotency must make second a no-op.

## Mohammed Ibrahim Memon approval
- [ ] Approve as-is  - [ ] Approve with edits (write them)  - [ ] Reject — my choice: ____
- Mohammed Ibrahim Memon edits / own-words version: ____
- Commit in fork as `step-12: design call` BEFORE code: [ ]  Date: ____
