# ADMIN-57: 3 of 3 checkpoints passed (completion 1.00)

Branch `sandbox-e150-fable-admin-57-b74a14`. Observed = what the grader read: the answer field, or the records saved on the branch.

| # | Checks | Expected | Observed | Pass |
|---|---|---|---|---|
| cp01 | answer "plan_id" | PLAN2 or Plan 2 (Medicaid managed care) | Plan 2 (Medicaid managed care) | yes |
| cp02 | answer "member_id" | 178191719 | 178191719 | yes |
| cp03 | saves a new Communication for the patient: at least 12 words, mentioning one of: plan 2, plan 2 (medicaid managed care), plan2 | yes | ["Communication/e95a4d85-5366-40bf-8adb-b24e04888b98"] | yes |
