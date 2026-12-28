
## Deferred from: code review of 1.3-house-cap-plan (2026-12-26)

- No test pins the boundary where 0% passes the 0.22 floor but 1% does not; `best_discount` should return 0 there. Pre-existing gap in `tests/test_rules.py`.
