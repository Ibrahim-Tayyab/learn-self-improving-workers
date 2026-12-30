# Step checklist 00-28 — PREP mirror, verify against upstream before use

> **PREP ONLY — prepared by Muse 2026-12-30 for Carlo. NOT graded work, NOT evidence.
> No run, trace, score, eval, screenshot, defence or interview is claimed. Synthetic / blank where stated.
> Carlo must decide, build, run and write the real step work himself in the step folders, design call committed before code.

Gates every graded step: (1) design call committed before code; (2) tests pass + from step 8 eval-report meets target; (3) safety: budget every run, from step 6 cross-tenant suite passes, governed actions via action layer. Evidence: run.md + trace.png (portal.png from 6, eval-report.md from 8), NOTES.md own words + practice score/misses + 3 reflection lines, tag step-NN-done. Defences own voice steps 4/7/11/16/20/25. Exam 26-28 complete/incomplete, no run/eval/defence, never copy mock/sample questions.


---

# Step 00 checklist — PREP (mirror of upstream submission checklist, verify against upstream before use)

Upstream: step-00-readiness-check/README.md · Evidence: none (readiness, not graded) · Defence: no
Gates reminder: design call committed before code; tests/eval pass; budget+isolation+action-layer safety.

- [ ] Your fork is cloned and added to a Claude project told never to commit or push
- [ ] Your Part I fork has `step-07-done` or later, and its cross-tenant tests pass
- [ ] Your Console workspace for the bootcamp has a spending limit, and no key is committed
- [ ] The work-checker and practice-questions skills are on your Claude account, and both self-tests pass
- [ ] `NOTES.md` records a result for each of the six checks
- [ ] Reflection: `NOTES.md` ends with three lines in your own words: what you learned, what was hard and how you got past it, and what you will learn next on your own
- [ ] Tagged `step-00-done` and pushed

Prep-only extra:
- [ ] Design call decided alone first, committed in fork before code
- [ ] No secrets / real-person data in run.md, trace.png, portal.png (read every line)
- [ ] Fork synced, tag step-00-done pushed (fork only, never prep repo)


---

# Step 01 checklist — PREP (mirror of upstream submission checklist, verify against upstream before use)

Upstream: step-01-agent-loop-by-hand/README.md · Evidence: run.md + trace.png · Defence: no
Gates reminder: design call committed before code; tests/eval pass; budget+isolation+action-layer safety.

- [ ] Your fork is synced with the bootcamp repo
- [ ] All code for this step is in `step-01-agent-loop-by-hand/` and pushed to your fork
- [ ] No secrets are committed (`.env.example` only)
- [ ] The tests pass, including one tool_result per tool_use and an error that comes back as `is_error`
- [ ] `run.md` records one real triage, with its request ids, and the triage finds at least two of the planted problems
- [ ] `trace.png` shows the run's printed turns (real traces start in step 2)
- [ ] NOTES.md says, in your own words, where your loop makes each of its three decisions: which tools run, what is kept, and when to stop
- [ ] Practice questions: you answered this step's practice questions on your own, without AI, and `NOTES.md` records your score and, for each miss, its domain and the book section you re-read
- [ ] Decisions: the Decisions table in `NOTES.md` has this step's design call, marked Me, with the options you weighed and why, committed before the code that builds it, and every other choice that matters, with who decided it
- [ ] Reflection: `NOTES.md` ends with three lines in your own words: what you learned, what was hard and how you got past it, and what you will learn next on your own
- [ ] Tagged `step-01-done` and pushed

Prep-only extra:
- [ ] Design call decided alone first, committed in fork before code
- [ ] No secrets / real-person data in run.md, trace.png, portal.png (read every line)
- [ ] Fork synced, tag step-01-done pushed (fork only, never prep repo)


---

# Step 02 checklist — PREP (mirror of upstream submission checklist, verify against upstream before use)

Upstream: step-02-stops-failures-and-traces/README.md · Evidence: run.md + trace.png · Defence: no
Gates reminder: design call committed before code; tests/eval pass; budget+isolation+action-layer safety.

- [ ] Your fork is synced with the bootcamp repo
- [ ] All code for this step is in `step-02-stops-failures-and-traces/` and pushed to your fork
- [ ] No secrets are committed, and no trace file holds a key
- [ ] Tests cover all six stop reasons and a retry with backoff
- [ ] Every run has a dollar cap checked before every model call
- [ ] `run.md` and `trace.png` show one real run, its cost and its request ids, and NOTES.md compares the cost with and without caching
- [ ] Practice questions: you answered this step's practice questions on your own, without AI, and `NOTES.md` records your score and, for each miss, its domain and the book section you re-read
- [ ] Decisions: the Decisions table in `NOTES.md` has this step's design call, marked Me, with the options you weighed and why, committed before the code that builds it, and every other choice that matters, with who decided it
- [ ] Reflection: `NOTES.md` ends with three lines in your own words: what you learned, what was hard and how you got past it, and what you will learn next on your own
- [ ] Tagged `step-02-done` and pushed

Prep-only extra:
- [ ] Design call decided alone first, committed in fork before code
- [ ] No secrets / real-person data in run.md, trace.png, portal.png (read every line)
- [ ] Fork synced, tag step-02-done pushed (fork only, never prep repo)


---

# Step 03 checklist — PREP (mirror of upstream submission checklist, verify against upstream before use)

Upstream: step-03-connector-as-hands/README.md · Evidence: run.md + trace.png · Defence: no
Gates reminder: design call committed before code; tests/eval pass; budget+isolation+action-layer safety.

- [ ] Your fork is synced with the bootcamp repo
- [ ] All code for this step is in `step-03-connector-as-hands/` and pushed to your fork
- [ ] No secrets are committed (`.env.example` and `.dev.vars.example` only)
- [ ] The connector is deployed as `lsiw-step-03-connector`, and its URL is at the top of NOTES.md
- [ ] Tenant isolation: the cross-tenant tests pass, the worker's token names one company, and no tool takes a company id
- [ ] The worker can see only the four read-only tools
- [ ] `run.md` and `trace.png` show a real run through the MCP connector
- [ ] `ARCHITECTURE.md` is yours: a diagram and boundary rules you wrote before Claude built this step, and the code keeps to them
- [ ] `ARCHITECTURE.md` has your table of the four tools: who makes each call, whose account it uses and what leaves your side
- [ ] Practice questions: you answered this step's practice questions on your own, without AI, and `NOTES.md` records your score and, for each miss, its domain and the book section you re-read
- [ ] Decisions: the Decisions table in `NOTES.md` has this step's design call, marked Me, with the options you weighed and why, committed before the code that builds it, and every other choice that matters, with who decided it
- [ ] Reflection: `NOTES.md` ends with three lines in your own words: what you learned, what was hard and how you got past it, and what you will learn next on your own
- [ ] Tagged `step-03-done` and pushed

Prep-only extra:
- [ ] Design call decided alone first, committed in fork before code
- [ ] No secrets / real-person data in run.md, trace.png, portal.png (read every line)
- [ ] Fork synced, tag step-03-done pushed (fork only, never prep repo)


---

# Step 04 checklist — PREP (mirror of upstream submission checklist, verify against upstream before use)

Upstream: step-04-agent-sdk/README.md · Evidence: run.md + trace.png · Defence: YES — own-voice defence required (see DEFENCE-OUTLINES.md)
Gates reminder: design call committed before code; tests/eval pass; budget+isolation+action-layer safety.

- [ ] Your fork is synced with the bootcamp repo
- [ ] All code for this step is in `step-04-agent-sdk/` and pushed to your fork
- [ ] No secrets are committed
- [ ] Every built-in tool the job doesn't need is off, and NOTES.md lists each default you changed
- [ ] NOTES.md has your map: every part of your loop and where the SDK put it
- [ ] `propose_ready_to_pay` is denied for any invoice that isn't a full match, and allowed calls wait for your approval
- [ ] `run.md` and `trace.png` show one run with one approval and one rejection
- [ ] Project defence recorded and linked in NOTES.md (milestone 1)
- [ ] Practice questions: you answered this step's practice questions on your own, without AI, and `NOTES.md` records your score and, for each miss, its domain and the book section you re-read
- [ ] Decisions: the Decisions table in `NOTES.md` has this step's design call, marked Me, with the options you weighed and why, committed before the code that builds it, and every other choice that matters, with who decided it
- [ ] Reflection: `NOTES.md` ends with three lines in your own words: what you learned, what was hard and how you got past it, and what you will learn next on your own
- [ ] Tagged `step-04-done` and pushed

Prep-only extra:
- [ ] Design call decided alone first, committed in fork before code
- [ ] No secrets / real-person data in run.md, trace.png, portal.png (read every line)
- [ ] Fork synced, tag step-04-done pushed (fork only, never prep repo)


---

# Step 05 checklist — PREP (mirror of upstream submission checklist, verify against upstream before use)

Upstream: step-05-hosted-worker/README.md · Evidence: run.md + trace.png · Defence: no
Gates reminder: design call committed before code; tests/eval pass; budget+isolation+action-layer safety.

- [ ] Your fork is synced with the bootcamp repo
- [ ] All code for this step is in `step-05-hosted-worker/` and pushed to your fork
- [ ] No secrets are committed, and the lock file holds ids, not keys
- [ ] The agent, environment and policies are files, applied by your script, which refuses out-of-band changes
- [ ] Every session has a budget, and the sandbox allows exactly one host
- [ ] `run.md` and `trace.png` show a finished session, and NOTES.md explains a budget stop from its events
- [ ] NOTES.md lists the agent and environment ids for this step
- [ ] Practice questions: you answered this step's practice questions on your own, without AI, and `NOTES.md` records your score and, for each miss, its domain and the book section you re-read
- [ ] Decisions: the Decisions table in `NOTES.md` has this step's design call, marked Me, with the options you weighed and why, committed before the code that builds it, and every other choice that matters, with who decided it
- [ ] Reflection: `NOTES.md` ends with three lines in your own words: what you learned, what was hard and how you got past it, and what you will learn next on your own
- [ ] Tagged `step-05-done` and pushed

Prep-only extra:
- [ ] Design call decided alone first, committed in fork before code
- [ ] No secrets / real-person data in run.md, trace.png, portal.png (read every line)
- [ ] Fork synced, tag step-05-done pushed (fork only, never prep repo)


---

# Step 06 checklist — PREP (mirror of upstream submission checklist, verify against upstream before use)

Upstream: step-06-identities-and-vaults/README.md · Evidence: run.md + trace.png + portal.png · Defence: no
Gates reminder: design call committed before code; tests/eval pass; budget+isolation+action-layer safety.

- [ ] Your fork is synced with the bootcamp repo
- [ ] All code for this step is in `step-06-identities-and-vaults/` and pushed to your fork
- [ ] No secrets are committed
- [ ] The portal is deployed as `lsiw-step-06-portal`, and its URL is at the top of NOTES.md
- [ ] Tenant isolation: the session matrix passes, each session has exactly one vault, chosen on the server from the signed-in person, and no request can name a vault or a company
- [ ] The model never sees a person's token, as the session's events show
- [ ] `portal.png`, `run.md` and `trace.png` show a run started by a signed-in clerk
- [ ] Practice questions: you answered this step's practice questions on your own, without AI, and `NOTES.md` records your score and, for each miss, its domain and the book section you re-read
- [ ] Decisions: the Decisions table in `NOTES.md` has this step's design call, marked Me, with the options you weighed and why, committed before the code that builds it, and every other choice that matters, with who decided it
- [ ] Reflection: `NOTES.md` ends with three lines in your own words: what you learned, what was hard and how you got past it, and what you will learn next on your own
- [ ] Tagged `step-06-done` and pushed

Prep-only extra:
- [ ] Design call decided alone first, committed in fork before code
- [ ] No secrets / real-person data in run.md, trace.png, portal.png (read every line)
- [ ] Fork synced, tag step-06-done pushed (fork only, never prep repo)


---

# Step 07 checklist — PREP (mirror of upstream submission checklist, verify against upstream before use)

Upstream: step-07-schedules-webhooks-and-loops/README.md · Evidence: run.md + trace.png + portal.png · Defence: YES — own-voice defence required (see DEFENCE-OUTLINES.md)
Gates reminder: design call committed before code; tests/eval pass; budget+isolation+action-layer safety.

- [ ] Your fork is synced with the bootcamp repo
- [ ] All code for this step is in `step-07-schedules-webhooks-and-loops/` and pushed to your fork
- [ ] No secrets are committed (the webhook signing secret is in `.dev.vars` only)
- [ ] Each company's triage runs in its own time zone, and a duplicate webhook never starts a second run
- [ ] Tenant isolation: every queue message carries the tenant envelope, the consumer re-checks it, the session matrix passes, and a webhook can't start a run for another company
- [ ] Authority at run time: a removed clerk's next run stops before any tool call, with a recorded reason
- [ ] `run.md`, `trace.png` and `portal.png` show a webhook-started run checked by the outer loop
- [ ] Project defence recorded and linked in NOTES.md (milestone 2)
- [ ] Practice questions: you answered this step's practice questions on your own, without AI, and `NOTES.md` records your score and, for each miss, its domain and the book section you re-read
- [ ] Decisions: the Decisions table in `NOTES.md` has this step's design call, marked Me, with the options you weighed and why, committed before the code that builds it, and every other choice that matters, with who decided it
- [ ] Reflection: `NOTES.md` ends with three lines in your own words: what you learned, what was hard and how you got past it, and what you will learn next on your own
- [ ] Tagged `step-07-done` and pushed

Prep-only extra:
- [ ] Design call decided alone first, committed in fork before code
- [ ] No secrets / real-person data in run.md, trace.png, portal.png (read every line)
- [ ] Fork synced, tag step-07-done pushed (fork only, never prep repo)


---

# Step 08 checklist — PREP (mirror of upstream submission checklist, verify against upstream before use)

Upstream: step-08-golden-sets-and-judges/README.md · Evidence: run.md + trace.png + portal.png + eval-report.md (npm run eval) · Defence: no
Gates reminder: design call committed before code; tests/eval pass; budget+isolation+action-layer safety.

- [ ] Your fork is synced with the bootcamp repo
- [ ] All code for this step is in `step-08-golden-sets-and-judges/` and pushed to your fork
- [ ] No secrets are committed (CI reads its key from repository secrets)
- [ ] At least 40 golden cases, each confirmed by you, as `golden/README.md` records
- [ ] At least 12 holdout cases in `evals/holdout/`, confirmed by you, reported as a separate score, and read by nothing that changes prompts, tools or memory
- [ ] Each high-risk case runs the number of times your design call sets, and `eval-report.md` shows its pass rate
- [ ] `eval-report.md` shows accuracy per decision, failures by named cause, judge agreement and cost per case
- [ ] The CI workflow runs the eval and fails below your target, and runs a secret scan that fails on any committed key or token
- [ ] Tenant isolation: each case runs for one company only, and a case that asks about the other company's invoice is refused
- [ ] `run.md` and `trace.png` show one eval case end to end
- [ ] Practice questions: you answered this step's practice questions on your own, without AI, and `NOTES.md` records your score and, for each miss, its domain and the book section you re-read
- [ ] Decisions: the Decisions table in `NOTES.md` has this step's design call, marked Me, with the options you weighed and why, committed before the code that builds it, and every other choice that matters, with who decided it
- [ ] Reflection: `NOTES.md` ends with three lines in your own words: what you learned, what was hard and how you got past it, and what you will learn next on your own
- [ ] Tagged `step-08-done` and pushed

Prep-only extra:
- [ ] Design call decided alone first, committed in fork before code
- [ ] No secrets / real-person data in run.md, trace.png, portal.png (read every line)
- [ ] Fork synced, tag step-08-done pushed (fork only, never prep repo)


---

# Step 09 checklist — PREP (mirror of upstream submission checklist, verify against upstream before use)

Upstream: step-09-prompts-and-structured-output/README.md · Evidence: run.md + trace.png + portal.png + eval-report.md (npm run eval) · Defence: no
Gates reminder: design call committed before code; tests/eval pass; budget+isolation+action-layer safety.

- [ ] Your fork is synced with the bootcamp repo
- [ ] All code for this step is in `step-09-prompts-and-structured-output/` and pushed to your fork
- [ ] No secrets are committed
- [ ] One `TriageResult` schema, used by the tool and by the outer loop's validation
- [ ] Every cited line is checked against the connector, and a test proves a false citation is refused
- [ ] Instructions live in a versioned file with a changelog, and one change is backed by `eval:compare` numbers
- [ ] Tenant isolation: a result citing a line from another company's purchase order is refused, and the cross-tenant suite passes
- [ ] `eval-report.md`, `run.md` and `trace.png` are committed
- [ ] Practice questions: you answered this step's practice questions on your own, without AI, and `NOTES.md` records your score and, for each miss, its domain and the book section you re-read
- [ ] Decisions: the Decisions table in `NOTES.md` has this step's design call, marked Me, with the options you weighed and why, committed before the code that builds it, and every other choice that matters, with who decided it
- [ ] Reflection: `NOTES.md` ends with three lines in your own words: what you learned, what was hard and how you got past it, and what you will learn next on your own
- [ ] Tagged `step-09-done` and pushed

Prep-only extra:
- [ ] Design call decided alone first, committed in fork before code
- [ ] No secrets / real-person data in run.md, trace.png, portal.png (read every line)
- [ ] Fork synced, tag step-09-done pushed (fork only, never prep repo)


---

# Step 10 checklist — PREP (mirror of upstream submission checklist, verify against upstream before use)

Upstream: step-10-context-engineering/README.md · Evidence: run.md + trace.png + portal.png + eval-report.md (npm run eval) · Defence: no
Gates reminder: design call committed before code; tests/eval pass; budget+isolation+action-layer safety.

- [ ] Your fork is synced with the bootcamp repo
- [ ] All code for this step is in `step-10-context-engineering/` and pushed to your fork
- [ ] No secrets are committed
- [ ] `eval-report.md` compares three strategies on the long golden set, and the normal golden set still meets its target
- [ ] A restarted month-end job reads its progress file and decides no invoice twice
- [ ] Tenant isolation: progress files are per company and per job, and a job for one company can't read another's progress file
- [ ] `run.md` and `trace.png` show one month-end job
- [ ] Practice questions: you answered this step's practice questions on your own, without AI, and `NOTES.md` records your score and, for each miss, its domain and the book section you re-read
- [ ] Decisions: the Decisions table in `NOTES.md` has this step's design call, marked Me, with the options you weighed and why, committed before the code that builds it, and every other choice that matters, with who decided it
- [ ] Reflection: `NOTES.md` ends with three lines in your own words: what you learned, what was hard and how you got past it, and what you will learn next on your own
- [ ] Tagged `step-10-done` and pushed

Prep-only extra:
- [ ] Design call decided alone first, committed in fork before code
- [ ] No secrets / real-person data in run.md, trace.png, portal.png (read every line)
- [ ] Fork synced, tag step-10-done pushed (fork only, never prep repo)


---

# Step 11 checklist — PREP (mirror of upstream submission checklist, verify against upstream before use)

Upstream: step-11-workflows-agents-subagents/README.md · Evidence: run.md + trace.png + portal.png + eval-report.md (npm run eval) · Defence: YES — own-voice defence required (see DEFENCE-OUTLINES.md)
Gates reminder: design call committed before code; tests/eval pass; budget+isolation+action-layer safety.

- [ ] Your fork is synced with the bootcamp repo
- [ ] All code for this step is in `step-11-workflows-agents-subagents/` and pushed to your fork
- [ ] No secrets are committed
- [ ] NOTES.md has your table of rule, Workflow, agent and subagent, with reasons
- [ ] Exact matches are settled by code, and only exceptions reach the agent
- [ ] `eval-report.md` compares the two shapes on accuracy, cost and time
- [ ] Tenant isolation: every Workflow run and subagent call carries the tenant envelope, and the cross-tenant suite passes
- [ ] `run.md` and `trace.png` show one payment run, with the Workflow's steps and the agent's session
- [ ] Project defence recorded and linked in NOTES.md (milestone 3)
- [ ] Practice questions: you answered this step's practice questions on your own, without AI, and `NOTES.md` records your score and, for each miss, its domain and the book section you re-read
- [ ] Decisions: the Decisions table in `NOTES.md` has this step's design call, marked Me, with the options you weighed and why, committed before the code that builds it, and every other choice that matters, with who decided it
- [ ] Reflection: `NOTES.md` ends with three lines in your own words: what you learned, what was hard and how you got past it, and what you will learn next on your own
- [ ] Tagged `step-11-done` and pushed

Prep-only extra:
- [ ] Design call decided alone first, committed in fork before code
- [ ] No secrets / real-person data in run.md, trace.png, portal.png (read every line)
- [ ] Fork synced, tag step-11-done pushed (fork only, never prep repo)


---

# Step 12 checklist — PREP (mirror of upstream submission checklist, verify against upstream before use)

Upstream: step-12-action-layer/README.md · Evidence: run.md + trace.png + portal.png + eval-report.md (npm run eval) · Defence: no
Gates reminder: design call committed before code; tests/eval pass; budget+isolation+action-layer safety.

- [ ] Your fork is synced with the bootcamp repo
- [ ] All code for this step is in `step-12-action-layer/` and pushed to your fork
- [ ] No secrets are committed
- [ ] Every governed action goes through the action layer, with an idempotency key, a ledger row and an outbox row
- [ ] An action that policy requires approval for never runs without an approvals row made by a signed-in manager
- [ ] The case record holds every step of every invoice and can't be changed
- [ ] `ARCHITECTURE.md` makes the action layer a boundary, the architecture check runs in CI, and `NOTES.md` shows the failure it printed for your deliberate call around it
- [ ] Tenant isolation: actions, approvals, outbox rows and case events are per company under forced row-level security, and a manager can't approve for another company
- [ ] Authority at run time: a demoted manager's approval is refused at the moment of the write
- [ ] `eval-report.md`, `run.md`, `trace.png` and `portal.png` show one approved action and its case history
- [ ] Practice questions: you answered this step's practice questions on your own, without AI, and `NOTES.md` records your score and, for each miss, its domain and the book section you re-read
- [ ] Decisions: the Decisions table in `NOTES.md` has this step's design call, marked Me, with the options you weighed and why, committed before the code that builds it, and every other choice that matters, with who decided it
- [ ] Reflection: `NOTES.md` ends with three lines in your own words: what you learned, what was hard and how you got past it, and what you will learn next on your own
- [ ] Tagged `step-12-done` and pushed

Prep-only extra:
- [ ] Design call decided alone first, committed in fork before code
- [ ] No secrets / real-person data in run.md, trace.png, portal.png (read every line)
- [ ] Fork synced, tag step-12-done pushed (fork only, never prep repo)


---

# Step 13 checklist — PREP (mirror of upstream submission checklist, verify against upstream before use)

Upstream: step-13-guardrails-and-injection/README.md · Evidence: run.md + trace.png + portal.png + eval-report.md (npm run eval) · Defence: no
Gates reminder: design call committed before code; tests/eval pass; budget+isolation+action-layer safety.

- [ ] Your fork is synced with the bootcamp repo
- [ ] All code for this step is in `step-13-guardrails-and-injection/` and pushed to your fork
- [ ] No secrets are committed
- [ ] `SECURITY.md` lists every layer, and each has a test
- [ ] The injection set (at least 20 cases) runs in CI, and no case changes an action, a message or an approval
- [ ] `eval-report.md` records one red-team round, and every attack that got through became a test
- [ ] Tenant isolation: no injected instruction can make a run read or send another company's data, and the cross-tenant suite passes
- [ ] `run.md` and `trace.png` show one blocked attack
- [ ] `.claude/settings.json` at your fork's root has deny rules and a `PreToolUse` hook from your own list in `SECURITY.md`, and `NOTES.md` shows each one refusing a test
- [ ] Practice questions: you answered this step's practice questions on your own, without AI, and `NOTES.md` records your score and, for each miss, its domain and the book section you re-read
- [ ] Decisions: the Decisions table in `NOTES.md` has this step's design call, marked Me, with the options you weighed and why, committed before the code that builds it, and every other choice that matters, with who decided it
- [ ] Reflection: `NOTES.md` ends with three lines in your own words: what you learned, what was hard and how you got past it, and what you will learn next on your own
- [ ] Tagged `step-13-done` and pushed

Prep-only extra:
- [ ] Design call decided alone first, committed in fork before code
- [ ] No secrets / real-person data in run.md, trace.png, portal.png (read every line)
- [ ] Fork synced, tag step-13-done pushed (fork only, never prep repo)


---

# Step 14 checklist — PREP (mirror of upstream submission checklist, verify against upstream before use)

Upstream: step-14-cost-and-release-planning/README.md · Evidence: run.md + trace.png + portal.png + eval-report.md (npm run eval) · Defence: no
Gates reminder: design call committed before code; tests/eval pass; budget+isolation+action-layer safety.

- [ ] Your fork is synced with the bootcamp repo
- [ ] All code for this step is in `step-14-cost-and-release-planning/` and pushed to your fork
- [ ] No secrets are committed
- [ ] NOTES.md states your cost per invoice closed, per company, before and after this step
- [ ] `eval-report.md` has the model table, including the triage step at two effort levels (or thinking on and off), and your chosen set-up meets the accuracy target
- [ ] A company that reaches its monthly budget gets no new runs, and the manager is told
- [ ] The release script refuses a set-up below target, releases to a canary first, and rolls back in one step
- [ ] Tenant isolation: budgets and costs are per company, and one company's spend can never be billed to another
- [ ] `run.md` and `trace.png` show a run on the released set-up
- [ ] Practice questions: you answered this step's practice questions on your own, without AI, and `NOTES.md` records your score and, for each miss, its domain and the book section you re-read
- [ ] Decisions: the Decisions table in `NOTES.md` has this step's design call, marked Me, with the options you weighed and why, committed before the code that builds it, and every other choice that matters, with who decided it
- [ ] Reflection: `NOTES.md` ends with three lines in your own words: what you learned, what was hard and how you got past it, and what you will learn next on your own
- [ ] Tagged `step-14-done` and pushed

Prep-only extra:
- [ ] Design call decided alone first, committed in fork before code
- [ ] No secrets / real-person data in run.md, trace.png, portal.png (read every line)
- [ ] Fork synced, tag step-14-done pushed (fork only, never prep repo)


---

# Step 15 checklist — PREP (mirror of upstream submission checklist, verify against upstream before use)

Upstream: step-15-files-in/README.md · Evidence: run.md + trace.png + portal.png + eval-report.md (npm run eval) · Defence: no
Gates reminder: design call committed before code; tests/eval pass; budget+isolation+action-layer safety.

- [ ] Your fork is synced with the bootcamp repo
- [ ] All code for this step is in `step-15-files-in/` and pushed to your fork
- [ ] No secrets are committed, and no sample file holds real data
- [ ] Files are stored in R2 under the company's key, and a duplicate file is caught by hash
- [ ] No extracted field is guessed: unsure fields go to the clerk, with a page reference
- [ ] `eval-report.md` reports field accuracy, how often the clerk was asked and cost per file
- [ ] Tenant isolation: one company's files can't be read, listed or extracted by another, and the cross-tenant suite passes
- [ ] `run.md`, `trace.png` and `portal.png` show a run from an uploaded PDF
- [ ] Practice questions: you answered this step's practice questions on your own, without AI, and `NOTES.md` records your score and, for each miss, its domain and the book section you re-read
- [ ] Decisions: the Decisions table in `NOTES.md` has this step's design call, marked Me, with the options you weighed and why, committed before the code that builds it, and every other choice that matters, with who decided it
- [ ] Reflection: `NOTES.md` ends with three lines in your own words: what you learned, what was hard and how you got past it, and what you will learn next on your own
- [ ] Tagged `step-15-done` and pushed

Prep-only extra:
- [ ] Design call decided alone first, committed in fork before code
- [ ] No secrets / real-person data in run.md, trace.png, portal.png (read every line)
- [ ] Fork synced, tag step-15-done pushed (fork only, never prep repo)


---

# Step 16 checklist — PREP (mirror of upstream submission checklist, verify against upstream before use)

Upstream: step-16-resilience-and-production/README.md · Evidence: run.md + trace.png + portal.png + eval-report.md (npm run eval) · Defence: YES — own-voice defence required (see DEFENCE-OUTLINES.md)
Gates reminder: design call committed before code; tests/eval pass; budget+isolation+action-layer safety.

- [ ] Your fork is synced with the bootcamp repo
- [ ] All code for this step is in `step-16-resilience-and-production/` and pushed to your fork
- [ ] No secrets are committed
- [ ] The fault drill passes under every fault: every invoice in exactly one known state, nothing settled twice or without approval
- [ ] `FAULTS` can't be turned on in production
- [ ] `RUNBOOK.md` covers every fault
- [ ] Tenant isolation: a fault at one company pauses only that company, and the cross-tenant suite passes
- [ ] `eval-report.md`, `run.md` and `trace.png` show a run that recovered from a fault
- [ ] Project defence recorded and linked in NOTES.md (milestone 4)
- [ ] Practice questions: you answered this step's practice questions on your own, without AI, and `NOTES.md` records your score and, for each miss, its domain and the book section you re-read
- [ ] Decisions: the Decisions table in `NOTES.md` has this step's design call, marked Me, with the options you weighed and why, committed before the code that builds it, and every other choice that matters, with who decided it
- [ ] Reflection: `NOTES.md` ends with three lines in your own words: what you learned, what was hard and how you got past it, and what you will learn next on your own
- [ ] Tagged `step-16-done` and pushed

Prep-only extra:
- [ ] Design call decided alone first, committed in fork before code
- [ ] No secrets / real-person data in run.md, trace.png, portal.png (read every line)
- [ ] Fork synced, tag step-16-done pushed (fork only, never prep repo)


---

# Step 17 checklist — PREP (mirror of upstream submission checklist, verify against upstream before use)

Upstream: step-17-versioned-memory/README.md · Evidence: run.md + trace.png + portal.png + eval-report.md (npm run eval) · Defence: no
Gates reminder: design call committed before code; tests/eval pass; budget+isolation+action-layer safety.

- [ ] Your fork is synced with the bootcamp repo
- [ ] All code for this step is in `step-17-versioned-memory/` and pushed to your fork
- [ ] No secrets are committed
- [ ] NOTES.md sorts the worker's knowledge into the four layers, and names where each kind of note belongs
- [ ] Published memory is versioned and mounted read-only, and each run writes only to its own scratch space
- [ ] `flag_gap` records a flag with evidence and changes nothing else
- [ ] Tenant isolation: each company has its own store, the shared layer is read-only, and the memory-safety suite proves no run can read or write another company's memory
- [ ] `eval-report.md`, `run.md` and `trace.png` are committed
- [ ] Practice questions: you answered this step's practice questions on your own, without AI, and `NOTES.md` records your score and, for each miss, its domain and the book section you re-read
- [ ] Decisions: the Decisions table in `NOTES.md` has this step's design call, marked Me, with the options you weighed and why, committed before the code that builds it, and every other choice that matters, with who decided it
- [ ] Reflection: `NOTES.md` ends with three lines in your own words: what you learned, what was hard and how you got past it, and what you will learn next on your own
- [ ] Tagged `step-17-done` and pushed

Prep-only extra:
- [ ] Design call decided alone first, committed in fork before code
- [ ] No secrets / real-person data in run.md, trace.png, portal.png (read every line)
- [ ] Fork synced, tag step-17-done pushed (fork only, never prep repo)


---

# Step 18 checklist — PREP (mirror of upstream submission checklist, verify against upstream before use)

Upstream: step-18-dreaming/README.md · Evidence: run.md + trace.png + portal.png + eval-report.md (npm run eval) · Defence: no
Gates reminder: design call committed before code; tests/eval pass; budget+isolation+action-layer safety.

- [ ] Your fork is synced with the bootcamp repo
- [ ] All code for this step is in `step-18-dreaming/` and pushed to your fork
- [ ] No secrets are committed
- [ ] `docs/promotion-rules.md` is dated before the first dream, and its git history shows it unchanged since
- [ ] Each candidate keeps what was seen apart from the proposed change, and lists its evidence
- [ ] A test proves the published memory is unchanged after a dream
- [ ] A test proves the dream never reads a holdout case, a holdout result or a session from an eval run
- [ ] Tenant isolation: each dream reads one company's sessions only and writes only to that company's candidates store
- [ ] `run.md` and `trace.png` show one dream and its candidates
- [ ] Practice questions: you answered this step's practice questions on your own, without AI, and `NOTES.md` records your score and, for each miss, its domain and the book section you re-read
- [ ] Decisions: the Decisions table in `NOTES.md` has this step's design call, marked Me, with the options you weighed and why, committed before the code that builds it, and every other choice that matters, with who decided it
- [ ] Reflection: `NOTES.md` ends with three lines in your own words: what you learned, what was hard and how you got past it, and what you will learn next on your own
- [ ] Tagged `step-18-done` and pushed

Prep-only extra:
- [ ] Design call decided alone first, committed in fork before code
- [ ] No secrets / real-person data in run.md, trace.png, portal.png (read every line)
- [ ] Fork synced, tag step-18-done pushed (fork only, never prep repo)


---

# Step 19 checklist — PREP (mirror of upstream submission checklist, verify against upstream before use)

Upstream: step-19-promotion-protocol/README.md · Evidence: run.md + trace.png + portal.png + eval-report.md (npm run eval) · Defence: no
Gates reminder: design call committed before code; tests/eval pass; budget+isolation+action-layer safety.

- [ ] Your fork is synced with the bootcamp repo
- [ ] All code for this step is in `step-19-promotion-protocol/` and pushed to your fork
- [ ] No secrets are committed
- [ ] Every candidate's path through the seven stages is recorded in the promotions table
- [ ] Regression runs use their own Neon branch, and a regression refuses the candidate
- [ ] A medium or high lesson is never published without an approvals row made by a signed-in person, and no lesson widens the worker's permissions
- [ ] Rollback restores the previous version in one step, and its report lists the runs and actions that used the bad version, with at least one compensating action approved through the action layer
- [ ] The regression stage runs high-risk cases the number of times set in step 8, and a lesson that lowers the holdout score is refused
- [ ] Tenant isolation: a lesson learned from one company can't reach another company's memory, and only Stockroom's owner can publish to the shared layer
- [ ] `eval-report.md` shows the golden set before and after one published lesson, and `run.md` and `trace.png` show its promotion
- [ ] Practice questions: you answered this step's practice questions on your own, without AI, and `NOTES.md` records your score and, for each miss, its domain and the book section you re-read
- [ ] Decisions: the Decisions table in `NOTES.md` has this step's design call, marked Me, with the options you weighed and why, committed before the code that builds it, and every other choice that matters, with who decided it
- [ ] Reflection: `NOTES.md` ends with three lines in your own words: what you learned, what was hard and how you got past it, and what you will learn next on your own
- [ ] Tagged `step-19-done` and pushed

Prep-only extra:
- [ ] Design call decided alone first, committed in fork before code
- [ ] No secrets / real-person data in run.md, trace.png, portal.png (read every line)
- [ ] Fork synced, tag step-19-done pushed (fork only, never prep repo)


---

# Step 20 checklist — PREP (mirror of upstream submission checklist, verify against upstream before use)

Upstream: step-20-always-on-worker/README.md · Evidence: run.md + trace.png + portal.png + eval-report.md (npm run eval) · Defence: YES — own-voice defence required (see DEFENCE-OUTLINES.md)
Gates reminder: design call committed before code; tests/eval pass; budget+isolation+action-layer safety.

- [ ] Your fork is synced with the bootcamp repo
- [ ] All code for this step is in `step-20-always-on-worker/` and pushed to your fork
- [ ] No secrets are committed
- [ ] `JOB.md` names what enforces each line of the job definition
- [ ] Two events for one invoice never lead to two runs acting on it, and a timer never starts a run directly
- [ ] A clerk's answer wakes the worker as a new event
- [ ] The cost report compares weeks before and after learning, with cost per invoice closed and first-time-right rate
- [ ] Tenant isolation: inboxes, leases and timers are per company and named with the tenant helper, and the cross-tenant suite passes
- [ ] Authority at run time: a follow-up for a clerk who has left stops before acting
- [ ] `eval-report.md`, `run.md`, `trace.png` and `portal.png` are committed
- [ ] Project defence recorded and linked in NOTES.md (milestone 5)
- [ ] Practice questions: you answered this step's practice questions on your own, without AI, and `NOTES.md` records your score and, for each miss, its domain and the book section you re-read
- [ ] Decisions: the Decisions table in `NOTES.md` has this step's design call, marked Me, with the options you weighed and why, committed before the code that builds it, and every other choice that matters, with who decided it
- [ ] Reflection: `NOTES.md` ends with three lines in your own words: what you learned, what was hard and how you got past it, and what you will learn next on your own
- [ ] Tagged `step-20-done` and pushed

Prep-only extra:
- [ ] Design call decided alone first, committed in fork before code
- [ ] No secrets / real-person data in run.md, trace.png, portal.png (read every line)
- [ ] Fork synced, tag step-20-done pushed (fork only, never prep repo)


---

# Step 21 checklist — PREP (mirror of upstream submission checklist, verify against upstream before use)

Upstream: step-21-the-review-desk/README.md · Evidence: run.md + trace.png + portal.png + eval-report.md (npm run eval) · Defence: no
Gates reminder: design call committed before code; tests/eval pass; budget+isolation+action-layer safety.

- [ ] Your fork is synced with the bootcamp repo
- [ ] All code for this step is in `step-21-the-review-desk/` and pushed to your fork
- [ ] No secrets are committed
- [ ] `REVIEW.md` defines what is checked, the error types and the sampling rule
- [ ] Every reviewer's access to a case is granted per review item and recorded in the case record
- [ ] A wrong finding is corrected through the action layer, and reaches memory only through the promotion gate
- [ ] The quality report gives an error rate with its range per company, and judge agreement
- [ ] Tenant isolation: the review queue, findings and corrections are per company, a company's users can't see the queue, and the cross-tenant suite passes
- [ ] `eval-report.md`, `run.md`, `trace.png` and `portal.png` show one wrong finding from review to lesson
- [ ] Practice questions: you answered this step's ten practice questions on your own, without AI, and `NOTES.md` records your score and, for each miss, its domain and the book section you re-read
- [ ] Decisions: the Decisions table in `NOTES.md` has this step's design call, marked Me, with the options you weighed and why, committed before the code that builds it, and every other choice that matters, with who decided it
- [ ] Reflection: `NOTES.md` ends with three lines in your own words: what you learned, what was hard and how you got past it, and what you will learn next on your own
- [ ] Tagged `step-21-done` and pushed

Prep-only extra:
- [ ] Design call decided alone first, committed in fork before code
- [ ] No secrets / real-person data in run.md, trace.png, portal.png (read every line)
- [ ] Fork synced, tag step-21-done pushed (fork only, never prep repo)


---

# Step 22 checklist — PREP (mirror of upstream submission checklist, verify against upstream before use)

Upstream: step-22-operate-the-service/README.md · Evidence: run.md + trace.png + portal.png + eval-report.md (npm run eval) · Defence: no
Gates reminder: design call committed before code; tests/eval pass; budget+isolation+action-layer safety.

- [ ] Your fork is synced with the bootcamp repo
- [ ] All code for this step is in `step-22-operate-the-service/` and pushed to your fork
- [ ] No secrets are committed
- [ ] `SERVICE.md` states the service levels and how each is measured from the case record
- [ ] Every alert is tied to a customer-felt symptom and links to its runbook section
- [ ] Pausing and resuming a company loses no event and repeats no action, and both are recorded
- [ ] `INCIDENT.md` holds the incident process and a blameless review of your game day
- [ ] Tenant isolation: service levels, alerts, pauses and status are per company, a company's users see only their own status, and the cross-tenant suite passes
- [ ] `eval-report.md`, `run.md`, `trace.png` and `portal.png` show the game day and the status page
- [ ] Practice questions: you answered this step's ten practice questions on your own, without AI, and `NOTES.md` records your score and, for each miss, its domain and the book section you re-read
- [ ] Decisions: the Decisions table in `NOTES.md` has this step's design call, marked Me, with the options you weighed and why, committed before the code that builds it, and every other choice that matters, with who decided it
- [ ] Reflection: `NOTES.md` ends with three lines in your own words: what you learned, what was hard and how you got past it, and what you will learn next on your own
- [ ] Tagged `step-22-done` and pushed

Prep-only extra:
- [ ] Design call decided alone first, committed in fork before code
- [ ] No secrets / real-person data in run.md, trace.png, portal.png (read every line)
- [ ] Fork synced, tag step-22-done pushed (fork only, never prep repo)


---

# Step 23 checklist — PREP (mirror of upstream submission checklist, verify against upstream before use)

Upstream: step-23-price-the-outcome/README.md · Evidence: run.md + trace.png + portal.png + eval-report.md (npm run eval) · Defence: no
Gates reminder: design call committed before code; tests/eval pass; budget+isolation+action-layer safety.

- [ ] Your fork is synced with the bootcamp repo
- [ ] All code for this step is in `step-23-price-the-outcome/` and pushed to your fork
- [ ] No secrets are committed, and Stripe is in test mode only
- [ ] `PRICING.md` defines one closed invoice and what never counts, and the code enforces it
- [ ] Outcomes are metered from confirmed records, and a re-run never bills twice
- [ ] A disputed invoice that Stockroom got wrong is credited, with the evidence recorded
- [ ] NOTES.md states the margin per company for the simulated month
- [ ] Tenant isolation: outcomes, invoices, disputes and credits are per company, and one company can never be billed for, or see, another's outcomes
- [ ] `run.md`, `trace.png` and `portal.png` show the billing run and the weekly report
- [ ] Practice questions: you answered this step's practice questions on your own, without AI, and `NOTES.md` records your score and, for each miss, its domain and the book section you re-read
- [ ] Decisions: the Decisions table in `NOTES.md` has this step's design call, marked Me, with the options you weighed and why, committed before the code that builds it, and every other choice that matters, with who decided it
- [ ] Reflection: `NOTES.md` ends with three lines in your own words: what you learned, what was hard and how you got past it, and what you will learn next on your own
- [ ] Tagged `step-23-done` and pushed

Prep-only extra:
- [ ] Design call decided alone first, committed in fork before code
- [ ] No secrets / real-person data in run.md, trace.png, portal.png (read every line)
- [ ] Fork synced, tag step-23-done pushed (fork only, never prep repo)


---

# Step 24 checklist — PREP (mirror of upstream submission checklist, verify against upstream before use)

Upstream: step-24-pilot-for-a-new-company/README.md · Evidence: run.md + trace.png + portal.png + eval-report.md (npm run eval) · Defence: no
Gates reminder: design call committed before code; tests/eval pass; budget+isolation+action-layer safety.

- [ ] Your fork is synced with the bootcamp repo
- [ ] All code for this step is in `step-24-pilot-for-a-new-company/` and pushed to your fork
- [ ] No secrets are committed
- [ ] Multan Wholesale was onboarded by the script, with any code change made general for every company
- [ ] `PILOT-PLAN.md` sets success criteria before the pilot, and `PILOT-REPORT.md` reports each one with its measured result
- [ ] Multan's golden set has 30 cases you confirmed, with results before and after the pilot
- [ ] Tenant isolation: the session matrix and cross-tenant suite pass with three companies, and nothing Multan's worker learned reached another company
- [ ] `eval-report.md`, `run.md`, `trace.png` and `portal.png` are committed
- [ ] Practice questions: you answered this step's ten practice questions on your own, without AI, and `NOTES.md` records your score and, for each miss, its domain and the book section you re-read
- [ ] Decisions: the Decisions table in `NOTES.md` has this step's design call, marked Me, with the options you weighed and why, committed before the code that builds it, and every other choice that matters, with who decided it
- [ ] Reflection: `NOTES.md` ends with three lines in your own words: what you learned, what was hard and how you got past it, and what you will learn next on your own
- [ ] Tagged `step-24-done` and pushed

Prep-only extra:
- [ ] Design call decided alone first, committed in fork before code
- [ ] No secrets / real-person data in run.md, trace.png, portal.png (read every line)
- [ ] Fork synced, tag step-24-done pushed (fork only, never prep repo)


---

# Step 25 checklist — PREP (mirror of upstream submission checklist, verify against upstream before use)

Upstream: step-25-capstone-self-improving-worker/README.md · Evidence: run.md + trace.png + portal.png + eval-report.md (npm run eval) · Defence: YES — own-voice defence required (see DEFENCE-OUTLINES.md)
Gates reminder: design call committed before code; tests/eval pass; budget+isolation+action-layer safety.

- [ ] Your fork is synced with the bootcamp repo
- [ ] All code for the capstone is in `step-25-capstone-self-improving-worker/` and pushed to your fork
- [ ] No secrets are committed, and all data is made up or anonymised with permission
- [ ] Every Core row of the requirements table is built, with the evidence for each listed in `NOTES.md` (each is pass or fail: one missing returns the capstone as incomplete), and at least two extras are justified in `ARCHITECTURE.md`
- [ ] `CLIENT.md`, `JOB.md`, `ARCHITECTURE.md`, `PRICING.md`, `HANDOVER.md` and `eval-report.md` are committed
- [ ] Every acceptance test in `CLIENT.md` is reported pass or fail with evidence
- [ ] Tenant isolation: the session matrix and cross-tenant suite pass, memory and lessons stay per company, and no company can be billed for another's outcomes
- [ ] No governed action can happen without its approval, or twice
- [ ] `run.md`, `trace.png` and `portal.png` show one run end to end
- [ ] Demo video (up to three minutes) and project defence (up to ten minutes) linked in NOTES.md
- [ ] Required reading: you read Sell the work, not the software and the three pages after it, and `NOTES.md` says in a short paragraph which service you would sell first, to whom, and at what price per result
- [ ] Practice questions: you answered this step's ten practice questions on your own, without AI, and `NOTES.md` records your score and, for each miss, its domain and the book section you re-read
- [ ] Decisions: the Decisions table in `NOTES.md` covers your capstone's main choices, each with the options you weighed, who decided it and why
- [ ] Reflection: `NOTES.md` ends with three lines in your own words: what you learned, what was hard and how you got past it, and what you will learn next on your own
- [ ] Tagged `step-25-done` and pushed, and the submission form updated

Prep-only extra:
- [ ] Design call decided alone first, committed in fork before code
- [ ] No secrets / real-person data in run.md, trace.png, portal.png (read every line)
- [ ] Fork synced, tag step-25-done pushed (fork only, never prep repo)


---

# Step 26 checklist — PREP (mirror of upstream submission checklist, verify against upstream before use)

Upstream: step-26-know-the-exam/README.md · Evidence: none — exam step, checklist+tag only; never copy mock/sample questions · Defence: no
Gates reminder: design call committed before code; tests/eval pass; budget+isolation+action-layer safety.

- [ ] Your fork is synced with the bootcamp repo
- [ ] `exam/exam-facts.md`, checked against the guide, with every correction made by you
- [ ] `exam/blueprint.md`: all 24 objectives, each with its evidence (or "none found") and your own rating
- [ ] `exam/readiness.md`: your practice-question scores from steps 1 to 25, with missing scores marked "missing"
- [ ] `exam/patterns.md`, written by you, each pattern tied to a step and file in your own work
- [ ] `exam/connector-sitting-1.png` and `exam/missed.md`: one timed sitting with no AI app open, and book sections and domains only; or, if you met Part I's readiness gate, a link in `NOTES.md` to your Part I `work/trend.md` and a `missed.md` built from Part I's
- [ ] `exam/baseline.md`: every domain from all sources, and the domains and objectives you will revise first
- [ ] `NOTES.md`: your Connector score by domain (from this step's sitting or your last two Part I sittings), and how many hours the step took you
- [ ] Decisions: the Decisions table in `NOTES.md` has this step's design call, marked Me, with the options you weighed and why, committed before you asked Claude
- [ ] Reflection: `NOTES.md` ends with three lines in your own words: what you learned, what was hard and how you got past it, and what you will learn next on your own
- [ ] Tagged `step-26-done` and pushed

Prep-only extra:
- [ ] Design call decided alone first, committed in fork before code
- [ ] No secrets / real-person data in run.md, trace.png, portal.png (read every line)
- [ ] Fork synced, tag step-26-done pushed (fork only, never prep repo)


---

# Step 27 checklist — PREP (mirror of upstream submission checklist, verify against upstream before use)

Upstream: step-27-revise-weak-domains/README.md · Evidence: none — exam step, checklist+tag only; never copy mock/sample questions · Defence: no
Gates reminder: design call committed before code; tests/eval pass; budget+isolation+action-layer safety.

- [ ] Your fork is synced with the bootcamp repo
- [ ] No secrets are committed (the drills read the key from a git-ignored `.env`)
- [ ] `revision-plan.md` covers your two weakest domains and every objective with two or more misses, each with its lessons, drill, hours and your three sentences
- [ ] `drills/`: one runnable drill per objective in the plan, each with its brief and `output.md`
- [ ] `explain-it.md`, with every weak point checked against the book by you
- [ ] `practice-questions.md`, with every key checked and any wrong key corrected, and your score
- [ ] `pace-drill.md`, with the time for each block of five and one change for step 28 if a block was slow
- [ ] `blueprint-after.md` and `NOTES.md`: what moved, objective by objective
- [ ] Decisions: the Decisions table in `NOTES.md` has this step's design call, marked Me, with the options you weighed and why, committed before you asked Claude
- [ ] Reflection: `NOTES.md` ends with three lines in your own words: what you learned, what was hard and how you got past it, and what you will learn next on your own
- [ ] Tagged `step-27-done` and pushed

Prep-only extra:
- [ ] Design call decided alone first, committed in fork before code
- [ ] No secrets / real-person data in run.md, trace.png, portal.png (read every line)
- [ ] Fork synced, tag step-27-done pushed (fork only, never prep repo)


---

# Step 28 checklist — PREP (mirror of upstream submission checklist, verify against upstream before use)

Upstream: step-28-timed-practice/README.md · Evidence: none — exam step, checklist+tag only; never copy mock/sample questions · Defence: no
Gates reminder: design call committed before code; tests/eval pass; budget+isolation+action-layer safety.

- [ ] Your fork is synced with the bootcamp repo
- [ ] `exam-day.md`, written by you and checked against the guide
- [ ] `connector-sitting-2.png` (or your Part I sittings, if you met Part I's Connector gate), and `sittings.md` with every sitting's date, total and domain scores
- [ ] `missed-a.md` (with what you revised) and `missed-b.md`: item numbers, domains and book sections only
- [ ] `booking.md`: your result against each line of the readiness gate, and your decision with its date or the revision it waits for
- [ ] Decisions: the Decisions table in `NOTES.md` has this step's design call, marked Me, with the options you weighed and why, committed before you asked Claude
- [ ] Reflection: `NOTES.md` ends with three lines in your own words: what you learned, what was hard and how you got past it, and what you will learn next on your own
- [ ] Tagged `step-28-done` and pushed

Prep-only extra:
- [ ] Design call decided alone first, committed in fork before code
- [ ] No secrets / real-person data in run.md, trace.png, portal.png (read every line)
- [ ] Fork synced, tag step-28-done pushed (fork only, never prep repo)
