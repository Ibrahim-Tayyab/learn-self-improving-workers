> **DRAFT SCRIPT (Muse-assisted)** — Step 07, 2min-walkthrough, ~210-265 words; fill every [CARLO: ...] from real work and record in your own voice. No score, interview or result is claimed.

# Step 07 — schedules, webhooks and loops, duplicates and retries (2min-walkthrough)

[0:00] Assalamualaikum. I am Mohammed Ibrahim Memon, and Step 07 is where my worker stops waiting for me. Schedules, webhooks and loops, with duplicates and retries treated as normal weather, not surprises. [CARLO: name the exact deliverable files you are showing on screen.]

[0:20] The brief I set myself was strict about ordering: verify first, deduplicate second, run third. [CARLO: state your real brief in one sentence.] If that order slips, a retry from the sender becomes real work done twice, and in an accounts-payable worker twice can mean money moved twice.

[0:50] Let me walk the path an event takes. [CARLO: walk the main screen or file slowly.] It lands in the inbox, its signature and shape are checked, and its identity is recorded before any run starts. Send the same event again and it is recognised and refused. [CARLO: show your real check and its real result.] The outer loop then picks up only work that is genuinely new. The outer loop matters here too. It does not poll blindly or rerun finished work to look busy; it picks up verified, deduplicated events and leaves the rest recorded with a reason. A schedule that fires while a previous run is still going has to queue or refuse, never overlap into the same case and race it.

[1:20] The weak point I found was in how a repeat or a stale refresh could sneak past. [CARLO: give your real example.] I tightened the rule at the inbox rather than patching the run afterwards, and repeated the exact delivery to prove it. [CARLO: show the rerun evidence.]

[1:45] What I would change next is mostly about visibility: clearer reasons recorded for every refusal. [CARLO: state what you would change next.] A worker that wakes itself has to explain itself, every single time. Thank you.
