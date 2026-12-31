# Step 02 design-call draft — Stops, failures and traces

> **DRAFT (Muse-assisted) — not evidence; Mohammed Ibrahim Memon must approve or edit from real work before any use.**

## Upstream question
the run's limits and retries

## Options weighed (draft)
- **Option A:** Generous limits, retry until success
- **Option B:** Hard caps checked before every model call: max turns, minutes, dollars; limited retries only for transient faults, then stop with reason

## Draft choice for Mohammed Ibrahim Memon to approve/edit
**B**

## Why (draft reasoning — Mohammed Ibrahim Memon rewrite in own words)
Budget on every run is a safety gate; infinite retry can burn money and double-act.

## Rejected option and why
A rejected: cost and double-settle risk.

## What evidence would change this
Raise a cap only with trace evidence of legitimate runs hitting it.

## Edge case to answer in defence / tests
Model loops calling same tool — stop reason must be recorded, not silent.

## Mohammed Ibrahim Memon approval
- [ ] Approve as-is  - [ ] Approve with edits (write them)  - [ ] Reject — my choice: ____
- Mohammed Ibrahim Memon edits / own-words version: ____
- Commit in fork as `step-02: design call` BEFORE code: [ ]  Date: ____
