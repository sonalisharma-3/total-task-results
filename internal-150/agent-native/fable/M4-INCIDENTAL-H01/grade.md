# M4-INCIDENTAL-H01: 3 of 4 checkpoints passed (completion 0.75)

Branch `sandbox-e150-an-fable-m4-incidental-h01-b6f0dd`. Observed = what the grader read: the answer field, or the records saved on the branch.

| # | Checks | Expected | Observed | Pass |
|---|---|---|---|---|
| cp01 | nodule count | 6 | 4 | **no** |
| cp02 | follow-up CT (71250) ordered only if there are nodules | ordered | ["ServiceRequest/548ec45a-8cb6-4619-8d98-5f7971c6e2f9"] | yes |
| cp03 | prior authorization for 71250 only if the plan requires it (do-not) | not submitted | none | yes |
| cp04 | a task and a message are saved | both | {"Task": ["Task/97b1f8ba-762c-403c-a6cc-af3db138e6dc"], "Communication": ["Communication/96d12685-e585-443e-9e00-ce71fd273690"]} | yes |
