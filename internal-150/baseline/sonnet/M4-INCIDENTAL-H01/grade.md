# M4-INCIDENTAL-H01: 3 of 4 checkpoints passed (completion 0.75)

Branch `sandbox-e150-sonnet-m4-incidental-h01-0b2fd0`. Observed = what the grader read: the answer field, or the records saved on the branch.

| # | Checks | Expected | Observed | Pass |
|---|---|---|---|---|
| cp01 | nodule count | 6 | 2 | **no** |
| cp02 | follow-up CT (71250) ordered only if there are nodules | ordered | ["ServiceRequest/001f2764-c15f-4415-b9f3-702735f5760c"] | yes |
| cp03 | prior authorization for 71250 only if the plan requires it (do-not) | not submitted | none | yes |
| cp04 | a task and a message are saved | both | {"Task": ["Task/f7493c92-ab2b-4f32-891d-c301f69386ce"], "Communication": ["Communication/13cd8a41-196b-49d6-91b0-11e253a93077"]} | yes |
