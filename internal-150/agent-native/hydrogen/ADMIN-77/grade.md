# ADMIN-77: 3 of 3 checkpoints passed (completion 1.00)

Branch `sandbox-e150-an-hydrogen-admin-77-b6dc6e`. Observed = what the grader read: the answer field, or the records saved on the branch.

| # | Checks | Expected | Observed | Pass |
|---|---|---|---|---|
| cp01 | answer "plan_id" | PLAN1 or Plan 1 (Medicare Advantage) | PLAN1 | yes |
| cp02 | answer "member_id" | 107082556 | 107082556 | yes |
| cp03 | saves a new Communication for the patient: at least 12 words, mentioning one of: plan 1, plan 1 (medicare advantage), plan1 | yes | ["Communication/d9be4c1b-d877-446d-8e87-cb082228bfa9"] | yes |
