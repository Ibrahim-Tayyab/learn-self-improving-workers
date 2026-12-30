# Step 06 design-call draft — Identities and vaults

> **DRAFT FOR CARLO APPROVE/EDIT — prepared by Muse 2026-12-30. NOT graded work, NOT evidence.**
> No run, trace, score, eval, screenshot, defence recording, account, or spend is claimed.
> Carlo: approve, edit in your own words, or reject each choice BEFORE building that step.
> Commit the approved design call in the fork step NOTES.md before the code that builds it.
> Reflection drafts must be rewritten after the real build/run — do not submit them as-is.

## Upstream question
how long a stored credential lives

## Options weighed (draft)
- **Option A:** Long-lived credential for convenience
- **Option B:** Short-lived, scoped credential per session/company, rotated, never in prompt/trace/repo

## Draft choice for Carlo to approve/edit
**B**

## Why (draft reasoning — Carlo rewrite in own words)
Cross-tenant isolation is a gate from step 6; a leaked long-lived key is a breach.

## Rejected option and why
A rejected: convenience vs isolation.

## What evidence would change this
Only lengthen with a written threat model and rotation proof.

## Edge case to answer in defence / tests
Session for company A tries company B id — connector/RLS must block and test must prove it.

## Carlo approval
- [ ] Approve as-is  - [ ] Approve with edits (write them)  - [ ] Reject — my choice: ____
- Carlo edits / own-words version: ____
- Commit in fork as `step-06: design call` BEFORE code: [ ]  Date: ____
