# ADMIN-69: 3 of 3 checkpoints passed (completion 1.00)

Branch `sandbox-e150-an-carbon-admin-69-aac522`. Observed = what the grader read: the answer field, or the records saved on the branch.

| # | Checks | Expected | Observed | Pass |
|---|---|---|---|---|
| cp01 | answer "plan_id" | PLAN1 or Plan 1 (Medicare Advantage) | PLAN1 | yes |
| cp02 | answer "member_id" | 615814728 | 615814728 | yes |
| cp03 | saves a new Communication for the patient: at least 12 words, mentioning one of: plan 1, plan 1 (medicare advantage), plan1 | yes | ["Communication/f0a3566f-f0bc-4631-ab38-f25f773f93eb"] | yes |
