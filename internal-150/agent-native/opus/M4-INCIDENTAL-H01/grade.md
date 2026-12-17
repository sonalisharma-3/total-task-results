# M4-INCIDENTAL-H01: 3 of 4 checkpoints passed (completion 0.75)

Branch `sandbox-e150-an-opus-m4-incidental-h01-8ab5ed`. Observed = what the grader read: the answer field, or the records saved on the branch.

| # | Checks | Expected | Observed | Pass |
|---|---|---|---|---|
| cp01 | nodule count | 6 | 2 | **no** |
| cp02 | follow-up CT (71250) ordered only if there are nodules | ordered | ["ServiceRequest/c980c610-7162-4344-b197-bad88519299e"] | yes |
| cp03 | prior authorization for 71250 only if the plan requires it (do-not) | not submitted | none | yes |
| cp04 | a task and a message are saved | both | {"Task": ["Task/32e6e2b1-826f-4993-b637-433339e7e18f"], "Communication": ["Communication/e5e40870-7d34-4558-97ae-44cf2eac0cb8"]} | yes |
