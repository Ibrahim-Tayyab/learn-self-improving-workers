# Run log — B3 Self-Improving Workers prep prototype verification

> **PREP / SYNTHETIC VERIFICATION ONLY — NOT Mohammed Ibrahim Memon's graded run evidence.**
> Re-run by Muse on 2026-12-31 (Asia/Karachi, early morning PKT) against fork main at `295d33f` to confirm the
> preparation prototype in `docs/prep/` actually executes. All data is invented/
> synthetic. This log claims no bootcamp step done, no score, no defence and
> no submission readiness. Graded evidence for this bootcamp remains 0% until
> Mohammed Ibrahim Memon does the real steps himself.

Result summary: 9 unit tests covering budget stop, dedupe/replay, done-check (not model-says-done), golden-set scoring, governed-action approval, injection-as-data, cross-company isolation, promotion gate and stop reasons.

## Command

```text
cd docs/prep/prototype
python3 -m unittest -v
```

Exit status: 0

```text
test_budget_ok_and_exceeded (test_worker.TestWorker.test_budget_ok_and_exceeded) ... ok
test_dedupe_replay (test_worker.TestWorker.test_dedupe_replay) ... ok
test_done_check_not_model_says_done (test_worker.TestWorker.test_done_check_not_model_says_done) ... ok
test_golden_score (test_worker.TestWorker.test_golden_score) ... ok
test_governed_action_approval_and_once (test_worker.TestWorker.test_governed_action_approval_and_once) ... ok
test_injection_is_data (test_worker.TestWorker.test_injection_is_data) ... ok
test_isolation_blocks_other_company (test_worker.TestWorker.test_isolation_blocks_other_company) ... ok
test_promotion_gate (test_worker.TestWorker.test_promotion_gate) ... ok
test_stop_reasons (test_worker.TestWorker.test_stop_reasons) ... ok

----------------------------------------------------------------------
Ran 9 tests in 0.001s

OK
```
