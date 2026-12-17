# ADMIN-53: 1 of 3 checkpoints passed (completion 0.33)

Branch `sandbox-e150-sol-admin-53-081754`. Observed = what the grader read: the answer field, or the records saved on the branch.

| # | Checks | Expected | Observed | Pass |
|---|---|---|---|---|
| cp01 | answer "plan_id" | PLAN1 or Plan 1 (Medicare Advantage) | Plan 1 (Medicare Advantage) | yes |
| cp02 | answer "member_id" | 395170884 | null | **no** |
| cp03 | saves a new Communication for the patient: at least 12 words, mentioning one of: plan 1, plan 1 (medicare advantage), plan1 | yes | nothing saved | **no** |
