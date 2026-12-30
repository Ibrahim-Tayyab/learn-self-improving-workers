# Step 01 design-call draft — Agent loop by hand

> **DRAFT FOR CARLO APPROVE/EDIT — prepared by Muse 2026-12-30. NOT graded work, NOT evidence.**
> No run, trace, score, eval, screenshot, defence recording, account, or spend is claimed.
> Carlo: approve, edit in your own words, or reject each choice BEFORE building that step.
> Commit the approved design call in the fork step NOTES.md before the code that builds it.
> Reflection drafts must be rewritten after the real build/run — do not submit them as-is.

## Upstream question
what counts as a match

## Options weighed (draft)
- **Option A:** Exact match only: supplier, PO, quantity and price all identical
- **Option B:** Tolerance match: exact identity/PO, small price/quantity variance within a written threshold, everything else exception

## Draft choice for Carlo to approve/edit
**B with a tight written threshold Carlo sets**

## Why (draft reasoning — Carlo rewrite in own words)
Real invoices have rounding; exact-only floods the clerk with trivia, loose matching risks paying wrong amounts — threshold must be explicit and tested.

## Rejected option and why
A rejected as sole rule (too brittle); unlimited tolerance rejected (unsafe).

## What evidence would change this
If golden-set exceptions show threshold too tight/loose, change it by dated decision row with eval evidence.

## Edge case to answer in defence / tests
Duplicate invoice that also matches — match rule must never override duplicate hold.

## Carlo approval
- [ ] Approve as-is  - [ ] Approve with edits (write them)  - [ ] Reject — my choice: ____
- Carlo edits / own-words version: ____
- Commit in fork as `step-01: design call` BEFORE code: [ ]  Date: ____
