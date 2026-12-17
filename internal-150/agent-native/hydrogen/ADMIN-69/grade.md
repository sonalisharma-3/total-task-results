# ADMIN-69: 3 of 3 checkpoints passed (completion 1.00)

Branch `sandbox-e150-an-hydrogen-admin-69-ee8ac5`. Observed = what the grader read: the answer field, or the records saved on the branch.

| # | Checks | Expected | Observed | Pass |
|---|---|---|---|---|
| cp01 | answer "plan_id" | PLAN1 or Plan 1 (Medicare Advantage) | PLAN1 | yes |
| cp02 | answer "member_id" | 615814728 | 615814728 | yes |
| cp03 | saves a new Communication for the patient: at least 12 words, mentioning one of: plan 1, plan 1 (medicare advantage), plan1 | yes | ["Communication/325e860f-3d6a-44f8-b780-af9de078e670"] | yes |
