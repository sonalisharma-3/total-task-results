# ADMIN-77: 3 of 3 checkpoints passed (completion 1.00)

Branch `sandbox-e150-an-astra-admin-77-c9e014`. Observed = what the grader read: the answer field, or the records saved on the branch.

| # | Checks | Expected | Observed | Pass |
|---|---|---|---|---|
| cp01 | answer "plan_id" | PLAN1 or Plan 1 (Medicare Advantage) | PLAN1 | yes |
| cp02 | answer "member_id" | 107082556 | 107082556 | yes |
| cp03 | saves a new Communication for the patient: at least 12 words, mentioning one of: plan 1, plan 1 (medicare advantage), plan1 | yes | ["Communication/ac259c97-3b12-4cb3-aa65-5a95e5437e4a"] | yes |
