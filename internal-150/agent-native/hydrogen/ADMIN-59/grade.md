# ADMIN-59: 3 of 3 checkpoints passed (completion 1.00)

Branch `sandbox-e150-an-hydrogen-admin-59-d230ac`. Observed = what the grader read: the answer field, or the records saved on the branch.

| # | Checks | Expected | Observed | Pass |
|---|---|---|---|---|
| cp01 | answer "plan_id" | PLAN2 or Plan 2 (Medicaid managed care) | PLAN2 | yes |
| cp02 | answer "member_id" | 369224667 | 369224667 | yes |
| cp03 | saves a new Communication for the patient: at least 12 words, mentioning one of: plan 2, plan 2 (medicaid managed care), plan2 | yes | ["Communication/f7df6c74-74d6-4fae-878c-f4bfd5a16334"] | yes |
