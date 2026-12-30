# Step 02 design-call draft — Stops, failures and traces

> **DRAFT FOR CARLO APPROVE/EDIT — prepared by Muse 2026-12-30. NOT graded work, NOT evidence.**
> No run, trace, score, eval, screenshot, defence recording, account, or spend is claimed.
> Carlo: approve, edit in your own words, or reject each choice BEFORE building that step.
> Commit the approved design call in the fork step NOTES.md before the code that builds it.
> Reflection drafts must be rewritten after the real build/run — do not submit them as-is.

## Upstream question
the run's limits and retries

## Options weighed (draft)
- **Option A:** Generous limits, retry until success
- **Option B:** Hard caps checked before every model call: max turns, minutes, dollars; limited retries only for transient faults, then stop with reason

## Draft choice for Carlo to approve/edit
**B**

## Why (draft reasoning — Carlo rewrite in own words)
Budget on every run is a safety gate; infinite retry can burn money and double-act.

## Rejected option and why
A rejected: cost and double-settle risk.

## What evidence would change this
Raise a cap only with trace evidence of legitimate runs hitting it.

## Edge case to answer in defence / tests
Model loops calling same tool — stop reason must be recorded, not silent.

## Carlo approval
- [ ] Approve as-is  - [ ] Approve with edits (write them)  - [ ] Reject — my choice: ____
- Carlo edits / own-words version: ____
- Commit in fork as `step-02: design call` BEFORE code: [ ]  Date: ____
