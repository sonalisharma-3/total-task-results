# ADMIN-77: 3 of 3 checkpoints passed (completion 1.00)

Branch `sandbox-e150-carbon-admin-77-fcd801`. Observed = what the grader read: the answer field, or the records saved on the branch.

| # | Checks | Expected | Observed | Pass |
|---|---|---|---|---|
| cp01 | answer "plan_id" | PLAN1 or Plan 1 (Medicare Advantage) | Plan 1 (Medicare Advantage) | yes |
| cp02 | answer "member_id" | 107082556 | 107082556 | yes |
| cp03 | saves a new Communication for the patient: at least 12 words, mentioning one of: plan 1, plan 1 (medicare advantage), plan1 | yes | ["Communication/d6500202-dedc-4163-9ce5-3c439cc95915"] | yes |
