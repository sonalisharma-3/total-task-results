# ADMIN-43: 3 of 3 checkpoints passed (completion 1.00)

Branch `sandbox-e150-opus-admin-43-b64992`. Observed = what the grader read: the answer field, or the records saved on the branch.

| # | Checks | Expected | Observed | Pass |
|---|---|---|---|---|
| cp01 | answer "plan_id" | PLAN1 or Plan 1 (Medicare Advantage) | Plan 1 (Medicare Advantage) | yes |
| cp02 | answer "member_id" | 351696901 | 351696901 | yes |
| cp03 | saves a new Communication for the patient: at least 12 words, mentioning one of: plan 1, plan 1 (medicare advantage), plan1 | yes | ["Communication/59720335-7cb3-495f-a6fe-59129f160f50"] | yes |
