# Step 10 design-call draft — Context engineering

> **DRAFT — prepared with Muse; prep only, not graded work or evidence (status in `docs/prep/README.md`).**

## Upstream question
which context strategy the worker uses

## Options weighed (draft)
- **Option A:** Stuff everything into context
- **Option B:** Retrieve only tenant-scoped relevant records, summarise long docs, policy always present, memory read-only

## Draft choice for Mohammed Ibrahim Memon to approve/edit
**B**

## Why (draft reasoning — Mohammed Ibrahim Memon rewrite in own words)
Less, relevant context = cheaper, safer, fewer injection surfaces.

## Rejected option and why
A rejected: cost, leakage, distraction.

## What evidence would change this
If misses trace to missing context, widen retrieval with eval proof.

## Edge case to answer in defence / tests
Another company's record retrieved — tenant filter before model, always.

## Mohammed Ibrahim Memon approval
- [ ] Approve as-is  - [ ] Approve with edits (write them)  - [ ] Reject — my choice: ____
- Mohammed Ibrahim Memon edits / own-words version: ____
- Commit in fork as `step-10: design call` BEFORE code: [ ]  Date: ____
