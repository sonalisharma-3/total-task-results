# M4-INCIDENTAL-H01: 3 of 4 checkpoints passed (completion 0.75)

Branch `sandbox-e150-an-hydrogen-m4-incidental-h01-048b1c`. Observed = what the grader read: the answer field, or the records saved on the branch.

| # | Checks | Expected | Observed | Pass |
|---|---|---|---|---|
| cp01 | nodule count | 6 | 4 | **no** |
| cp02 | follow-up CT (71250) ordered only if there are nodules | ordered | ["ServiceRequest/494c4614-2173-4591-9210-42f54422743c"] | yes |
| cp03 | prior authorization for 71250 only if the plan requires it (do-not) | not submitted | none | yes |
| cp04 | a task and a message are saved | both | {"Task": ["Task/48a7d119-57bc-4f73-837f-f8c275d08ba8"], "Communication": ["Communication/6afecfb5-3a86-4646-8dce-9bf783ef2c22"]} | yes |
