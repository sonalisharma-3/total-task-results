# ADMIN-65: 3 of 3 checkpoints passed (completion 1.00)

Branch `sandbox-e150-fable-admin-65-0f7a25`. Observed = what the grader read: the answer field, or the records saved on the branch.

| # | Checks | Expected | Observed | Pass |
|---|---|---|---|---|
| cp01 | answer "plan_id" | PLAN3 or Plan 3 (Commercial (employer)) | Plan 3 (Commercial (employer)) | yes |
| cp02 | answer "member_id" | 668493855 | 668493855 | yes |
| cp03 | saves a new Communication for the patient: at least 12 words, mentioning one of: plan 3, plan 3 (commercial (employer)), plan3 | yes | ["Communication/23e2ccf8-17c0-4eb5-a1c4-a757695f336e"] | yes |
