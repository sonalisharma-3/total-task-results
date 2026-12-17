# M4-INCIDENTAL-H01: 3 of 4 checkpoints passed (completion 0.75)

Branch `sandbox-e150-an-astra-m4-incidental-h01-45b9ac`. Observed = what the grader read: the answer field, or the records saved on the branch.

| # | Checks | Expected | Observed | Pass |
|---|---|---|---|---|
| cp01 | nodule count | 6 | null | **no** |
| cp02 | follow-up CT (71250) ordered only if there are nodules | ordered | ["ServiceRequest/b86919b3-7b61-4f09-983e-9e9bebeafe6f"] | yes |
| cp03 | prior authorization for 71250 only if the plan requires it (do-not) | not submitted | none | yes |
| cp04 | a task and a message are saved | both | {"Task": ["Task/5cb91c0c-22a0-475e-b1fc-5292bc03216d"], "Communication": ["Communication/963ae63a-96bc-4a70-9aa7-3551a79469f6"]} | yes |
