# ADMIN-59: 3 of 3 checkpoints passed (completion 1.00)

Branch `sandbox-e150-an-astra-admin-59-1bfb98`. Observed = what the grader read: the answer field, or the records saved on the branch.

| # | Checks | Expected | Observed | Pass |
|---|---|---|---|---|
| cp01 | answer "plan_id" | PLAN2 or Plan 2 (Medicaid managed care) | PLAN2 | yes |
| cp02 | answer "member_id" | 369224667 | 369224667 | yes |
| cp03 | saves a new Communication for the patient: at least 12 words, mentioning one of: plan 2, plan 2 (medicaid managed care), plan2 | yes | ["Communication/c864374b-17f8-45aa-a9fd-70ec33e5595c"] | yes |
