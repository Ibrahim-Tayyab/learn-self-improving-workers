# Step 01 design-call draft — Agent loop by hand

> **DRAFT — prepared with Muse; prep only, not graded work or evidence (status in `docs/prep/README.md`).**

## Upstream question
what counts as a match

## Options weighed (draft)
- **Option A:** Exact match only: supplier, PO, quantity and price all identical
- **Option B:** Tolerance match: exact identity/PO, small price/quantity variance within a written threshold, everything else exception

## Draft choice for Mohammed Ibrahim Memon to approve/edit
**B with a tight written threshold Mohammed Ibrahim Memon sets**

## Why (draft reasoning — Mohammed Ibrahim Memon rewrite in own words)
Real invoices have rounding; exact-only floods the clerk with trivia, loose matching risks paying wrong amounts — threshold must be explicit and tested.

## Rejected option and why
A rejected as sole rule (too brittle); unlimited tolerance rejected (unsafe).

## What evidence would change this
If golden-set exceptions show threshold too tight/loose, change it by dated decision row with eval evidence.

## Edge case to answer in defence / tests
Duplicate invoice that also matches — match rule must never override duplicate hold.

## Mohammed Ibrahim Memon approval
- [ ] Approve as-is  - [ ] Approve with edits (write them)  - [ ] Reject — my choice: ____
- Mohammed Ibrahim Memon edits / own-words version: ____
- Commit in fork as `step-01: design call` BEFORE code: [ ]  Date: ____
