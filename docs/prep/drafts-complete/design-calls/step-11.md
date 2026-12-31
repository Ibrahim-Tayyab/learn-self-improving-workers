# Step 11 design-call draft — Workflows, agents, subagents

> **DRAFT — Muse prep, not a completed step; no run, score, interview or result is claimed here.**

## Upstream question
the shape of the job

## Options weighed (draft)
- **Option A:** One big agent does everything
- **Option B:** Deterministic workflow for known steps, agent only where judgement needed, subagents only with scoped tools/budget

## Draft choice for Mohammed Ibrahim Memon to approve/edit
**B**

## Why (draft reasoning — Mohammed Ibrahim Memon rewrite in own words)
Predictable parts should be code; agent freedom only where it earns its cost/risk.

## Rejected option and why
A rejected: hard to test, expensive, unsafe.

## What evidence would change this
Move a step workflow->agent only with eval showing code cannot handle variance.

## Edge case to answer in defence / tests
Subagent exceeds budget or asks for governed action — parent must stop it.

## Mohammed Ibrahim Memon approval
- [ ] Approve as-is  - [ ] Approve with edits (write them)  - [ ] Reject — my choice: ____
- Mohammed Ibrahim Memon edits / own-words version: ____
- Commit in fork as `step-11: design call` BEFORE code: [ ]  Date: ____
