# ADMIN-77: 3 of 3 checkpoints passed (completion 1.00)

Branch `sandbox-e150-fable-admin-77-4b83cf`. Observed = what the grader read: the answer field, or the records saved on the branch.

| # | Checks | Expected | Observed | Pass |
|---|---|---|---|---|
| cp01 | answer "plan_id" | PLAN1 or Plan 1 (Medicare Advantage) | Plan 1 (Medicare Advantage) | yes |
| cp02 | answer "member_id" | 107082556 | 107082556 | yes |
| cp03 | saves a new Communication for the patient: at least 12 words, mentioning one of: plan 1, plan 1 (medicare advantage), plan1 | yes | ["Communication/5a0cb75b-1812-43c6-986f-302351b05f97"] | yes |
