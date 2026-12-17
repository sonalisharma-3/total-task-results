# ADMIN-57: 3 of 3 checkpoints passed (completion 1.00)

Branch `sandbox-e150-an-sol-admin-57-cfd648`. Observed = what the grader read: the answer field, or the records saved on the branch.

| # | Checks | Expected | Observed | Pass |
|---|---|---|---|---|
| cp01 | answer "plan_id" | PLAN2 or Plan 2 (Medicaid managed care) | PLAN2 | yes |
| cp02 | answer "member_id" | 178191719 | 178191719 | yes |
| cp03 | saves a new Communication for the patient: at least 12 words, mentioning one of: plan 2, plan 2 (medicaid managed care), plan2 | yes | ["Communication/65935fad-4d8a-483d-acfb-633886d62c8b"] | yes |
