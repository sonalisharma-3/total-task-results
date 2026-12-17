# ADMIN-63: 3 of 3 checkpoints passed (completion 1.00)

Branch `sandbox-e150-an-fable-admin-63-65f17a`. Observed = what the grader read: the answer field, or the records saved on the branch.

| # | Checks | Expected | Observed | Pass |
|---|---|---|---|---|
| cp01 | answer "plan_id" | PLAN2 or Plan 2 (Medicaid managed care) | PLAN2 | yes |
| cp02 | answer "member_id" | 408836716 | 408836716 | yes |
| cp03 | saves a new Communication for the patient: at least 12 words, mentioning one of: plan 2, plan 2 (medicaid managed care), plan2 | yes | ["Communication/cdd85666-fa8f-47f1-ae5e-963b36133f18"] | yes |
