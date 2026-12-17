# ADMIN-49: 3 of 3 checkpoints passed (completion 1.00)

Branch `sandbox-e150-carbon-admin-49-6ceb2a`. Observed = what the grader read: the answer field, or the records saved on the branch.

| # | Checks | Expected | Observed | Pass |
|---|---|---|---|---|
| cp01 | answer "plan_id" | PLAN1 or Plan 1 (Medicare Advantage) | Plan 1 (Medicare Advantage) | yes |
| cp02 | answer "member_id" | 883976700 | 883976700 | yes |
| cp03 | saves a new Communication for the patient: at least 12 words, mentioning one of: plan 1, plan 1 (medicare advantage), plan1 | yes | ["Communication/8d8ccc2d-9f3d-4aaf-aa18-cb4ae455b1cf"] | yes |
