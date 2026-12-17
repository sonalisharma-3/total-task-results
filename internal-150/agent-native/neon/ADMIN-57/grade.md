# ADMIN-57: 3 of 3 checkpoints passed (completion 1.00)

Branch `sandbox-e150-an-neon-admin-57-660895`. Observed = what the grader read: the answer field, or the records saved on the branch.

| # | Checks | Expected | Observed | Pass |
|---|---|---|---|---|
| cp01 | answer "plan_id" | PLAN2 or Plan 2 (Medicaid managed care) | PLAN2 | yes |
| cp02 | answer "member_id" | 178191719 | 178191719 | yes |
| cp03 | saves a new Communication for the patient: at least 12 words, mentioning one of: plan 2, plan 2 (medicaid managed care), plan2 | yes | ["Communication/a30ec33c-670d-47ac-864e-28a7e6b3f410"] | yes |
