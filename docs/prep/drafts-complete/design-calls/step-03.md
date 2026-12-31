# Step 03 design-call draft — Connector as hands

> **DRAFT (Muse-assisted) — not evidence; Mohammed Ibrahim Memon must approve or edit from real work before any use.**

## Upstream question
how the tables record credits, short shipments and duplicates

## Options weighed (draft)
- **Option A:** Free-text notes on the invoice row
- **Option B:** Typed tables/rows: credit, short-shipment and duplicate as explicit states with keys, org_id, and uniqueness constraints

## Draft choice for Mohammed Ibrahim Memon to approve/edit
**B**

## Why (draft reasoning — Mohammed Ibrahim Memon rewrite in own words)
Typed state is queryable, testable and tenant-safe; notes cannot enforce no-double-settle.

## Rejected option and why
A rejected: unenforceable, leaks across reports.

## What evidence would change this
If a new document type appears, add a typed state, not a note.

## Edge case to answer in defence / tests
Same invoice number from two suppliers / two companies — keys must include tenant+supplier.

## Mohammed Ibrahim Memon approval
- [ ] Approve as-is  - [ ] Approve with edits (write them)  - [ ] Reject — my choice: ____
- Mohammed Ibrahim Memon edits / own-words version: ____
- Commit in fork as `step-03: design call` BEFORE code: [ ]  Date: ____
