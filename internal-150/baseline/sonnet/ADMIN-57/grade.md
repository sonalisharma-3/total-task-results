# ADMIN-57: 3 of 3 checkpoints passed (completion 1.00)

Branch `sandbox-e150-sonnet-admin-57-186433`. Observed = what the grader read: the answer field, or the records saved on the branch.

| # | Checks | Expected | Observed | Pass |
|---|---|---|---|---|
| cp01 | answer "plan_id" | PLAN2 or Plan 2 (Medicaid managed care) | Plan 2 (Medicaid managed care) | yes |
| cp02 | answer "member_id" | 178191719 | 178191719 | yes |
| cp03 | saves a new Communication for the patient: at least 12 words, mentioning one of: plan 2, plan 2 (medicaid managed care), plan2 | yes | ["Communication/12969ced-b8a1-4695-b7e4-7e7f242c91e0"] | yes |
