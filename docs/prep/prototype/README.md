# prototype/ — synthetic self-improving-worker guardrails (prep only)

> **SYNTHETIC PREP — NOT graded evidence.** No model, account, run, trace or score is claimed.
> Pure Python, invented company/person ids, no real data. Mohammed Ibrahim Memon builds the real worker
> per step in the official step folders; this only proves the guardrail shapes in advance.

- `worker.py` — tenant isolation, trigger dedupe, per-run budget, supplier-text-is-data
  injection flags, checker-verified done, golden-set scoring, promotion gate
  (improve + no regression), governed action (human approval, settle exactly once), stop reasons.
- `test_worker.py` — 9 unit tests. Run: `python3 -m unittest -v` in this folder.
- Verified output: `../b3-verified/PROTOTYPE-VERIFICATION.md`.
