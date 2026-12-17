# ADMIN-53: 3 of 3 checkpoints passed (completion 1.00)

Branch `sandbox-e150-carbon-admin-53-6bf72a`. Observed = what the grader read: the answer field, or the records saved on the branch.

| # | Checks | Expected | Observed | Pass |
|---|---|---|---|---|
| cp01 | answer "plan_id" | PLAN1 or Plan 1 (Medicare Advantage) | Plan 1 (Medicare Advantage) | yes |
| cp02 | answer "member_id" | 395170884 | 395170884 | yes |
| cp03 | saves a new Communication for the patient: at least 12 words, mentioning one of: plan 1, plan 1 (medicare advantage), plan1 | yes | ["Communication/2fa331b0-f66b-4b95-abd7-43d6b3b74a88"] | yes |
