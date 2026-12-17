# ADMIN-69: 3 of 3 checkpoints passed (completion 1.00)

Branch `sandbox-e150-an-luna-admin-69-a17f43`. Observed = what the grader read: the answer field, or the records saved on the branch.

| # | Checks | Expected | Observed | Pass |
|---|---|---|---|---|
| cp01 | answer "plan_id" | PLAN1 or Plan 1 (Medicare Advantage) | PLAN1 | yes |
| cp02 | answer "member_id" | 615814728 | 615814728 | yes |
| cp03 | saves a new Communication for the patient: at least 12 words, mentioning one of: plan 1, plan 1 (medicare advantage), plan1 | yes | ["Communication/ff61cdc0-c65a-4a05-b78f-763104b2c50a"] | yes |
