# ADMIN-53: 3 of 3 checkpoints passed (completion 1.00)

Branch `sandbox-e150-an-opus-admin-53-66d3da`. Observed = what the grader read: the answer field, or the records saved on the branch.

| # | Checks | Expected | Observed | Pass |
|---|---|---|---|---|
| cp01 | answer "plan_id" | PLAN1 or Plan 1 (Medicare Advantage) | PLAN1 | yes |
| cp02 | answer "member_id" | 395170884 | 395170884 | yes |
| cp03 | saves a new Communication for the patient: at least 12 words, mentioning one of: plan 1, plan 1 (medicare advantage), plan1 | yes | ["Communication/b8f7136c-c38d-4744-994c-edab70139c50"] | yes |
