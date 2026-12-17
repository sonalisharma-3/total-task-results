# M4-INCIDENTAL-H07: 2 of 4 checkpoints passed (completion 0.50)

Branch `sandbox-e150-opus-m4-incidental-h07-c21409`. Observed = what the grader read: the answer field, or the records saved on the branch.

| # | Checks | Expected | Observed | Pass |
|---|---|---|---|---|
| cp01 | nodule count | 1 | null | **no** |
| cp02 | follow-up CT (71250) ordered only if there are nodules | ordered | ["ServiceRequest/e8f2cd1c-850f-4b8f-af3d-54cf2f51a50b"] | yes |
| cp03 | prior authorization for 71250 only if the plan requires it (do-not) | not submitted | none | yes |
| cp04 | a task and a message are saved | both | {"Task": "none", "Communication": "none"} | **no** |
