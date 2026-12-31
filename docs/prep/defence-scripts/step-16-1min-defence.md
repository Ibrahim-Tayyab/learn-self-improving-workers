> **DRAFT SCRIPT (Muse-assisted)** — Step 16, 1min-defence, ~115-165 words; fill every [CARLO: ...] from real work and record in your own voice. No score, interview or result is claimed.

# Step 16 — resilience and production fault behaviour (1min-defence)

[0:00] Mohammed Ibrahim Memon, Step 16. Anyone can demo the happy path. This step is what my worker does on a bad day, when a dependency fails in the middle of real work. [CARLO: name the deliverable on screen.]

[0:20] I injected faults on purpose: timeouts, refusals, half-finished actions. The worker has to stop safely, record where it stopped, and never quietly retry something consequential into a duplicate. The runbook says what a person does next. [CARLO: show your check and result.] A canary release is part of the same story: new behaviour meets a small slice of work first, so a bad version is caught by evidence, not by a customer's complaint.

[0:40] One drill exposed behaviour I did not want in production. [CARLO: your real example and fix.] The fix went into the failure handling, and the same fault was injected again to prove the new behaviour.

[0:55] Fail loudly, stop safely, recover by the book. That is the claim. Thank you.
