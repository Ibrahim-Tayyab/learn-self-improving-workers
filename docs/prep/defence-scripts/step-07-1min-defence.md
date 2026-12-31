> **DRAFT SCRIPT (Muse-assisted)** — Step 07, 1min-defence, ~115-165 words; fill every [CARLO: ...] from real work and record in your own voice. No score, interview or result is claimed.

# Step 07 — schedules, webhooks and loops, duplicates and retries (1min-defence)

[0:00] Mohammed Ibrahim Memon here, Step 07. A worker that only runs when I press a button is a demo. This step is about what wakes it up, and what stops it waking twice for the same event. [CARLO: name the deliverable on screen.]

[0:20] Schedules and webhooks both feed the same inbox. Every event is checked, deduplicated, and only then turned into a run, so a retried delivery does not become a second payment or a second email. A refused refresh is a feature here, not an error to hide. [CARLO: show your check and result.] Retries get the same treatment as duplicates: a sender retrying is normal behaviour, and my inbox, not the sender's politeness, is what protects the work from happening twice.

[0:40] The duplicate case is the one I tested hardest. [CARLO: your real example and fix.] The fix belonged in the dedupe rule, and the rerun had to show one run, not two polite ones.

[0:55] Wake up on time, wake up once, and refuse what should not refresh. That is this step in one line. Thank you.
