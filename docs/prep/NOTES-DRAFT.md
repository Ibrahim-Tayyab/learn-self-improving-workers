# NOTES DRAFT — B3 Self-Improving Workers prep prototype

> **DRAFT FOR CARLO REVIEW — prep notes only, not a step NOTES.md and not
> graded evidence.** Based only on the real run in `RUN-LOG-DEC31.md`
> (2026-12-31 (Asia/Karachi, early morning PKT), fork main `295d33f`).

- Verified behaviour: 9 unit tests covering budget stop, dedupe/replay, done-check (not model-says-done), golden-set scoring, governed-action approval, injection-as-data, cross-company isolation, promotion gate and stop reasons.
- How to reproduce: commands and exit statuses are in `RUN-LOG-DEC31.md`;
  run them from the folder shown there. No installs were needed beyond
  Python 3 / Node standard tooling already in this environment.
- Limits: synthetic data only; thresholds/rules are rehearsal defaults, not
  verified against any real handbook, customer, device or account.
- [CARLO: your own notes after reproducing — what you changed, broke or
  questioned, with dates.]
- Next real step: Mohammed Ibrahim Memon does the official step work himself in the step
  folder (own runs, own screenshots, own-voice defence); this draft is only
  preparation for that.
