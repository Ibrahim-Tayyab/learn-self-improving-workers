# docs/prep/ — B3 CCDV Self-Improving Workers core prep (Dec 30, 2026)

![B3 overview](assets/b3-overview.png)

![The improvement loop](assets/b3-loop.png)

![Synthetic prototype](assets/b3-prototype.png)

![Repository structure](assets/b3-structure.png)

> **PREP ONLY — prepared by Muse 2026-12-30 for Carlo. NOT graded work, NOT evidence.
> No run, trace, score, eval, screenshot, defence or interview is claimed. Synthetic / blank where stated.
> Carlo must decide, build, run and write the real step work himself in the step folders, design call committed before code.

This folder is the ONLY prep material pushed to Carlo's fork, clearly labelled.
It is not in any step folder, contains no NOTES.md/run.md/trace/eval-report, and must
not be presented to a grader as step work. Before final submission, Carlo should
confirm with admin whether to delete docs/prep/ from the fork so nothing is mistaken
for graded evidence (history would still show it; deleting is not hiding — it is labelled prep).

## Sanity check vs official upstream (read 2026-12-30)
- Upstream: panaversity/learn-self-improving-workers, local b3-upstream main 30d3c76.
- Fork: Ibrahim-Tayyab/learn-self-improving-workers (fork=true, parent panaversity/...,
  default main, was clean at upstream 30d3c76 before this prep commit).
- SUBMITTING.md: work in own fork, submit fork once via form, NO pull requests to upstream.
  Do not edit bootcamp files (README/AGENTS/SUBMITTING/docs/step READMEs); own notes go in
  step-folder NOTES.md. Step 00 not graded. Code per step folder, each step from previous.
- Accounts (Carlo's own): Anthropic Console bootcamp workspace + monthly spend limit + own key
  (hosted agents from step 5 named by step); Cloudflare Workers lsiw-step-NN-<part>;
  Neon own project, branch per step from step 3; Stripe test mode only (step 23).
- Tags: step-NN-done per finished+tested step (v2 suffix for fixes). This prep tag
  prep-ccdv-core-ready is NOT a step tag and earns nothing.
- Evidence per step: run.md (trigger/company/person/tools/stop/cost/request ids) + trace.png,
  portal.png from step 6, eval-report.md (npm run eval) from step 8, NOTES.md with URLs/resources
  + defence link where required. Synthetic data only; redact keys/names/emails before commit.
- Grading: steps 1-24 /10, pass >=7 + 3 gates (design call first; tests+eval target;
  safety/budget/isolation/action layer). Capstone 25 /20, pass >=14, >=7/10 core, every Core
  row gate, required-reading paragraph. Practice 1-25 recorded, score not graded.
  Exam 26-28 complete/incomplete. Defences 4/7/11/16/20/25 pass/fail, own voice, <=5 min (25 <=10).
- Submission form: SUBMITTING.md says "the link will be added here before the first cohort
  starts" — NOT yet public, no deadline stated there. Do not invent a form/deadline.
  Any /1000 overall conversion must be reconciled with admin/cohort rules when published.
- README: steps 00-28, capstone 25 (job of choice), exam 26-28; ~190-255h total estimate;
  Claude first, other/zero-cost model allowed if design/limits/records/tests unchanged
  (steps 4-5 on Claude advised if sitting CCDV-F). Client steps 1-20: Stockroom AP desk.

## Files here
- ARCHITECTURE-DRAFT.md — draft boundary for Carlo to react to, not his step-03 ARCHITECTURE.md
- DESIGN-CALL-QUESTIONS.md — upstream question per step, answers blank for Carlo
- STEP-CHECKLIST.md — per-step prep checklists mirrored from upstream, verify before use
- GOLDEN-SET-DRAFT.md / INJECTION-TESTS-DRAFT.md / BUDGET-TEMPLATE.md — synthetic, NOT RUN
- DEFENCE-OUTLINES.md — outline only, Carlo records own voice, no verbatim script
- CARLO-INPUTS.md — Anthropic spend/accounts/choices only Carlo can give
- EXAM-26-28-PLAN.md — exam prep plan, no scores/mocks claimed

- drafts-complete/ — design calls, reflections, defence scripts, exam drafts (approve/edit)
- defence-placeholder/ — generic-TTS PLACEHOLDER-NOT-CARLO-VOICE audio/video/transcripts, steps 4/7/11/16/20/25
- prototype/ — synthetic guardrail prototype + 9 unit tests (not evidence)
- assets/ — README images above
- b3-verified/ — Dec 30 gap-fix audit, prototype verification, manifest, Carlo actions

## Status
Prep: drafts complete + defence placeholder media + README images + synthetic prototype/tests
(tag prep-b3-verified-dec30). Graded work: 0%. Real runs/evals/own-voice defences: 0 — none claimed.
Next: Carlo inputs (CARLO-INPUTS.md), then step 00, then step 01 design call alone before code.
