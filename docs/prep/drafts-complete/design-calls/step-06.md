# Step 06 design-call draft — Identities and vaults

> **DRAFT — prepared with Muse; prep only, not graded work or evidence (status in `docs/prep/README.md`).**

## Upstream question
how long a stored credential lives

## Options weighed (draft)
- **Option A:** Long-lived credential for convenience
- **Option B:** Short-lived, scoped credential per session/company, rotated, never in prompt/trace/repo

## Draft choice for Mohammed Ibrahim Memon to approve/edit
**B**

## Why (draft reasoning — Mohammed Ibrahim Memon rewrite in own words)
Cross-tenant isolation is a gate from step 6; a leaked long-lived key is a breach.

## Rejected option and why
A rejected: convenience vs isolation.

## What evidence would change this
Only lengthen with a written threat model and rotation proof.

## Edge case to answer in defence / tests
Session for company A tries company B id — connector/RLS must block and test must prove it.

## Mohammed Ibrahim Memon approval
- [ ] Approve as-is  - [ ] Approve with edits (write them)  - [ ] Reject — my choice: ____
- Mohammed Ibrahim Memon edits / own-words version: ____
- Commit in fork as `step-06: design call` BEFORE code: [ ]  Date: ____
