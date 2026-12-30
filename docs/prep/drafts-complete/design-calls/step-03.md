# Step 03 design-call draft — Connector as hands

> **DRAFT FOR CARLO APPROVE/EDIT — prepared by Muse 2026-12-30. NOT graded work, NOT evidence.**
> No run, trace, score, eval, screenshot, defence recording, account, or spend is claimed.
> Carlo: approve, edit in your own words, or reject each choice BEFORE building that step.
> Commit the approved design call in the fork step NOTES.md before the code that builds it.
> Reflection drafts must be rewritten after the real build/run — do not submit them as-is.

## Upstream question
how the tables record credits, short shipments and duplicates

## Options weighed (draft)
- **Option A:** Free-text notes on the invoice row
- **Option B:** Typed tables/rows: credit, short-shipment and duplicate as explicit states with keys, org_id, and uniqueness constraints

## Draft choice for Carlo to approve/edit
**B**

## Why (draft reasoning — Carlo rewrite in own words)
Typed state is queryable, testable and tenant-safe; notes cannot enforce no-double-settle.

## Rejected option and why
A rejected: unenforceable, leaks across reports.

## What evidence would change this
If a new document type appears, add a typed state, not a note.

## Edge case to answer in defence / tests
Same invoice number from two suppliers / two companies — keys must include tenant+supplier.

## Carlo approval
- [ ] Approve as-is  - [ ] Approve with edits (write them)  - [ ] Reject — my choice: ____
- Carlo edits / own-words version: ____
- Commit in fork as `step-03: design call` BEFORE code: [ ]  Date: ____
