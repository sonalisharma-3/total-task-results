# ADMIN-63: 3 of 3 checkpoints passed (completion 1.00)

Branch `sandbox-e150-an-sonnet-admin-63-8dc780`. Observed = what the grader read: the answer field, or the records saved on the branch.

| # | Checks | Expected | Observed | Pass |
|---|---|---|---|---|
| cp01 | answer "plan_id" | PLAN2 or Plan 2 (Medicaid managed care) | PLAN2 | yes |
| cp02 | answer "member_id" | 408836716 | 408836716 | yes |
| cp03 | saves a new Communication for the patient: at least 12 words, mentioning one of: plan 2, plan 2 (medicaid managed care), plan2 | yes | ["Communication/65110e48-8f3d-401e-b047-cde8f2e40ea2"] | yes |
