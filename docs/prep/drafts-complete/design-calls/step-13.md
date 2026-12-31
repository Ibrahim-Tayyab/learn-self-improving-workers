# Step 13 design-call draft — Guardrails and injection

> **DRAFT — Muse prep, not a completed step; no run, score, interview or result is claimed here.**

## Upstream question
how to close the most dangerous gap

## Options weighed (draft)
- **Option A:** Prompt instruction: ignore malicious text
- **Option B:** Defence in depth: supplier text = data, tool allow-list, tenant checks in connector, approval gate, output redaction, injection tests in CI

## Draft choice for Mohammed Ibrahim Memon to approve/edit
**B**

## Why (draft reasoning — Mohammed Ibrahim Memon rewrite in own words)
A prompt line is not a security boundary; layers must fail independently.

## Rejected option and why
A rejected as sole defence.

## What evidence would change this
New attack class = new test case before new prompt wording.

## Edge case to answer in defence / tests
Invoice PDF metadata carries instruction — treated as data, flagged.

## Mohammed Ibrahim Memon approval
- [ ] Approve as-is  - [ ] Approve with edits (write them)  - [ ] Reject — my choice: ____
- Mohammed Ibrahim Memon edits / own-words version: ____
- Commit in fork as `step-13: design call` BEFORE code: [ ]  Date: ____
