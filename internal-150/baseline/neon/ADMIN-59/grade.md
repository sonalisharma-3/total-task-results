# ADMIN-59: 3 of 3 checkpoints passed (completion 1.00)

Branch `sandbox-e150-neon-admin-59-13d762`. Observed = what the grader read: the answer field, or the records saved on the branch.

| # | Checks | Expected | Observed | Pass |
|---|---|---|---|---|
| cp01 | answer "plan_id" | PLAN2 or Plan 2 (Medicaid managed care) | Plan 2 (Medicaid managed care) | yes |
| cp02 | answer "member_id" | 369224667 | 369224667 | yes |
| cp03 | saves a new Communication for the patient: at least 12 words, mentioning one of: plan 2, plan 2 (medicaid managed care), plan2 | yes | ["Communication/6ab157bb-abc7-4480-a736-34ce6d2c8ca7"] | yes |
