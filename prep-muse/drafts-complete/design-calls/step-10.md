# Step 10 design-call draft — Context engineering

> **DRAFT FOR CARLO APPROVE/EDIT — prepared by Muse 2026-12-30. NOT graded work, NOT evidence.**
> No run, trace, score, eval, screenshot, defence recording, account, or spend is claimed.
> Carlo: approve, edit in your own words, or reject each choice BEFORE building that step.
> Commit the approved design call in the fork step NOTES.md before the code that builds it.
> Reflection drafts must be rewritten after the real build/run — do not submit them as-is.

## Upstream question
which context strategy the worker uses

## Options weighed (draft)
- **Option A:** Stuff everything into context
- **Option B:** Retrieve only tenant-scoped relevant records, summarise long docs, policy always present, memory read-only

## Draft choice for Carlo to approve/edit
**B**

## Why (draft reasoning — Carlo rewrite in own words)
Less, relevant context = cheaper, safer, fewer injection surfaces.

## Rejected option and why
A rejected: cost, leakage, distraction.

## What evidence would change this
If misses trace to missing context, widen retrieval with eval proof.

## Edge case to answer in defence / tests
Another company's record retrieved — tenant filter before model, always.

## Carlo approval
- [ ] Approve as-is  - [ ] Approve with edits (write them)  - [ ] Reject — my choice: ____
- Carlo edits / own-words version: ____
- Commit in fork as `step-10: design call` BEFORE code: [ ]  Date: ____
