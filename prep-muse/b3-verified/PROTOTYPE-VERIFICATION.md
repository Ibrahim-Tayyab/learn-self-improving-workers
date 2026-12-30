# Prototype verification — synthetic, Dec 30, 2026

Command (in `prep-muse/prototype/`): `python3 -m unittest -v`
Result: **9 tests ran, OK** (budget, dedupe replay, isolation, injection-as-data,
done-check, golden score 0.75 on a 3/4 synthetic set, promotion gate, governed
action approval + no double-settle, stop reasons). Synthetic only — this is not a
step run, eval-report, trace or score, and earns nothing.
