# Step 11 design-call draft — Workflows, agents, subagents

> **DRAFT FOR CARLO APPROVE/EDIT — prepared by Muse 2026-12-30. NOT graded work, NOT evidence.**
> No run, trace, score, eval, screenshot, defence recording, account, or spend is claimed.
> Carlo: approve, edit in your own words, or reject each choice BEFORE building that step.
> Commit the approved design call in the fork step NOTES.md before the code that builds it.
> Reflection drafts must be rewritten after the real build/run — do not submit them as-is.

## Upstream question
the shape of the job

## Options weighed (draft)
- **Option A:** One big agent does everything
- **Option B:** Deterministic workflow for known steps, agent only where judgement needed, subagents only with scoped tools/budget

## Draft choice for Carlo to approve/edit
**B**

## Why (draft reasoning — Carlo rewrite in own words)
Predictable parts should be code; agent freedom only where it earns its cost/risk.

## Rejected option and why
A rejected: hard to test, expensive, unsafe.

## What evidence would change this
Move a step workflow->agent only with eval showing code cannot handle variance.

## Edge case to answer in defence / tests
Subagent exceeds budget or asks for governed action — parent must stop it.

## Carlo approval
- [ ] Approve as-is  - [ ] Approve with edits (write them)  - [ ] Reject — my choice: ____
- Carlo edits / own-words version: ____
- Commit in fork as `step-11: design call` BEFORE code: [ ]  Date: ____
