> **DRAFT SCRIPT (Muse-assisted)** — Step 16, 2min-walkthrough, ~210-265 words; fill every [CARLO: ...] from real work and record in your own voice. No score, interview or result is claimed.

# Step 16 — resilience and production fault behaviour (2min-walkthrough)

[0:00] Assalamualaikum, I am Mohammed Ibrahim Memon. Step 16 is resilience and production behaviour, so instead of showing you everything working, I will show you things breaking on purpose. [CARLO: name the exact deliverable files you are showing on screen.]

[0:20] The brief was to decide the failure behaviour before production decided it for me. [CARLO: state your real brief in one sentence.] Which faults retry, which stop the run, which need a person, and what gets recorded either way. A canary release then limits the blast radius when a new version misbehaves.

[0:50] Here is a fault drill running against the worker. [CARLO: walk the main screen or file slowly.] Watch what does not happen: no silent duplicate action, no half-written record presented as complete. The run stops in a known state, and the runbook entry for this fault tells the operator exactly what to check. [CARLO: show your real check and its real result.] Recovery is designed, not improvised. The record shows exactly where the run stopped, which actions completed, and which were never attempted, so resuming does not guess. Alerts point at symptoms a person can act on, and the runbook entry names the check to run first rather than telling the operator to simply try again.

[1:20] This drill found a real weakness the first time through. [CARLO: give your real example.] I changed the handling, not the test, because weakening the drill would have been lying to myself. Then the same fault went in again. [CARLO: show the rerun evidence.]

[1:45] What I would add next is more drills around the faults I have not met yet. [CARLO: state what you would change next.] Production will find them anyway; I would rather meet them in a drill. Thank you.
