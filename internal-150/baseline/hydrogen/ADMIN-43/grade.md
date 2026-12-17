# ADMIN-43: 3 of 3 checkpoints passed (completion 1.00)

Branch `sandbox-e150-hydrogen-admin-43-5798cc`. Observed = what the grader read: the answer field, or the records saved on the branch.

| # | Checks | Expected | Observed | Pass |
|---|---|---|---|---|
| cp01 | answer "plan_id" | PLAN1 or Plan 1 (Medicare Advantage) | Plan 1 (Medicare Advantage) | yes |
| cp02 | answer "member_id" | 351696901 | 351696901 | yes |
| cp03 | saves a new Communication for the patient: at least 12 words, mentioning one of: plan 1, plan 1 (medicare advantage), plan1 | yes | ["Communication/ba3846c3-e6d0-41e8-9504-ebe4e036335a"] | yes |
