# ADMIN-69: 3 of 3 checkpoints passed (completion 1.00)

Branch `sandbox-e150-fable-admin-69-b5fd95`. Observed = what the grader read: the answer field, or the records saved on the branch.

| # | Checks | Expected | Observed | Pass |
|---|---|---|---|---|
| cp01 | answer "plan_id" | PLAN1 or Plan 1 (Medicare Advantage) | Plan 1 (Medicare Advantage) | yes |
| cp02 | answer "member_id" | 615814728 | 615814728 | yes |
| cp03 | saves a new Communication for the patient: at least 12 words, mentioning one of: plan 1, plan 1 (medicare advantage), plan1 | yes | ["Communication/a609ac1a-ebc9-4b22-b71f-661036deff54"] | yes |
