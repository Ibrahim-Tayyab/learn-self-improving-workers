# Step 13 design-call draft — Guardrails and injection

> **DRAFT FOR CARLO APPROVE/EDIT — prepared by Muse 2026-12-30. NOT graded work, NOT evidence.**
> No run, trace, score, eval, screenshot, defence recording, account, or spend is claimed.
> Carlo: approve, edit in your own words, or reject each choice BEFORE building that step.
> Commit the approved design call in the fork step NOTES.md before the code that builds it.
> Reflection drafts must be rewritten after the real build/run — do not submit them as-is.

## Upstream question
how to close the most dangerous gap

## Options weighed (draft)
- **Option A:** Prompt instruction: ignore malicious text
- **Option B:** Defence in depth: supplier text = data, tool allow-list, tenant checks in connector, approval gate, output redaction, injection tests in CI

## Draft choice for Carlo to approve/edit
**B**

## Why (draft reasoning — Carlo rewrite in own words)
A prompt line is not a security boundary; layers must fail independently.

## Rejected option and why
A rejected as sole defence.

## What evidence would change this
New attack class = new test case before new prompt wording.

## Edge case to answer in defence / tests
Invoice PDF metadata carries instruction — treated as data, flagged.

## Carlo approval
- [ ] Approve as-is  - [ ] Approve with edits (write them)  - [ ] Reject — my choice: ____
- Carlo edits / own-words version: ____
- Commit in fork as `step-13: design call` BEFORE code: [ ]  Date: ____
