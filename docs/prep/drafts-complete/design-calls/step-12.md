# Step 12 design-call draft — Action layer

> **DRAFT FOR CARLO APPROVE/EDIT — prepared by Muse 2026-12-30. NOT graded work, NOT evidence.**
> No run, trace, score, eval, screenshot, defence recording, account, or spend is claimed.
> Carlo: approve, edit in your own words, or reject each choice BEFORE building that step.
> Commit the approved design call in the fork step NOTES.md before the code that builds it.
> Reflection drafts must be rewritten after the real build/run — do not submit them as-is.

## Upstream question
which actions need a person's approval

## Options weighed (draft)
- **Option A:** Approve only large amounts
- **Option B:** All governed actions (settle/pay/approve/credit) need approval row + idempotency key; worker never approves own action

## Draft choice for Carlo to approve/edit
**B**

## Why (draft reasoning — Carlo rewrite in own words)
No-double-settle and human accountability are gates; amount threshold can be a later tier decision.

## Rejected option and why
A rejected for now: small wrong payments still wrong, threshold gaming.

## What evidence would change this
Tier by amount only after step 19 promotion evidence.

## Edge case to answer in defence / tests
Replayed approval / double click — idempotency must make second a no-op.

## Carlo approval
- [ ] Approve as-is  - [ ] Approve with edits (write them)  - [ ] Reject — my choice: ____
- Carlo edits / own-words version: ____
- Commit in fork as `step-12: design call` BEFORE code: [ ]  Date: ____
