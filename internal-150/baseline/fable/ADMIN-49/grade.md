# ADMIN-49: 3 of 3 checkpoints passed (completion 1.00)

Branch `sandbox-e150-fable-admin-49-ae869d`. Observed = what the grader read: the answer field, or the records saved on the branch.

| # | Checks | Expected | Observed | Pass |
|---|---|---|---|---|
| cp01 | answer "plan_id" | PLAN1 or Plan 1 (Medicare Advantage) | Plan 1 (Medicare Advantage) | yes |
| cp02 | answer "member_id" | 883976700 | 883976700 | yes |
| cp03 | saves a new Communication for the patient: at least 12 words, mentioning one of: plan 1, plan 1 (medicare advantage), plan1 | yes | ["Communication/d7e88ef9-9826-4abf-8a48-c8e20e0ef4a0"] | yes |
