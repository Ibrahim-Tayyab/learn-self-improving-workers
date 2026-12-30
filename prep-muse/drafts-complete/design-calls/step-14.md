# Step 14 design-call draft — Cost and release planning

> **DRAFT FOR CARLO APPROVE/EDIT — prepared by Muse 2026-12-30. NOT graded work, NOT evidence.**
> No run, trace, score, eval, screenshot, defence recording, account, or spend is claimed.
> Carlo: approve, edit in your own words, or reject each choice BEFORE building that step.
> Commit the approved design call in the fork step NOTES.md before the code that builds it.
> Reflection drafts must be rewritten after the real build/run — do not submit them as-is.

## Upstream question
a model for each part

## Options weighed (draft)
- **Option A:** Strongest model everywhere
- **Option B:** Cheapest model that passes eval per part (classify/extract vs judge vs hard exception), Batch + caching where fits, per-company budget

## Draft choice for Carlo to approve/edit
**B (prices blank, Carlo records dated prices)**

## Why (draft reasoning — Carlo rewrite in own words)
Cost per closed invoice decides if service can be sold; strong model only where it changes outcome.

## Rejected option and why
A rejected: margin and budget risk.

## What evidence would change this
Re-tier when eval shows a cheaper model passes or a part fails.

## Edge case to answer in defence / tests
Price change / model deprecation — prices file dated, fallback named.

## Carlo approval
- [ ] Approve as-is  - [ ] Approve with edits (write them)  - [ ] Reject — my choice: ____
- Carlo edits / own-words version: ____
- Commit in fork as `step-14: design call` BEFORE code: [ ]  Date: ____
