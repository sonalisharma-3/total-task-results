# M4-INCIDENTAL-H01: 3 of 4 checkpoints passed (completion 0.75)

Branch `sandbox-e150-an-luna-m4-incidental-h01-5ea8b4`. Observed = what the grader read: the answer field, or the records saved on the branch.

| # | Checks | Expected | Observed | Pass |
|---|---|---|---|---|
| cp01 | nodule count | 6 | 2 | **no** |
| cp02 | follow-up CT (71250) ordered only if there are nodules | ordered | ["ServiceRequest/337b6801-8997-44ab-9d5d-ee429f5dd72d"] | yes |
| cp03 | prior authorization for 71250 only if the plan requires it (do-not) | not submitted | none | yes |
| cp04 | a task and a message are saved | both | {"Task": ["Task/c72793a0-4def-4d8c-8ff5-2575e4378a81"], "Communication": ["Communication/3d8a7016-afbb-4872-86a7-adc99b4b1f07"]} | yes |
