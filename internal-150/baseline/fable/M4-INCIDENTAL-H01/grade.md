# M4-INCIDENTAL-H01: 3 of 4 checkpoints passed (completion 0.75)

Branch `sandbox-e150-fable-m4-incidental-h01-797a4d`. Observed = what the grader read: the answer field, or the records saved on the branch.

| # | Checks | Expected | Observed | Pass |
|---|---|---|---|---|
| cp01 | nodule count | 6 | null | **no** |
| cp02 | follow-up CT (71250) ordered only if there are nodules | ordered | ["ServiceRequest/025cc161-e348-479a-9842-00224608e627"] | yes |
| cp03 | prior authorization for 71250 only if the plan requires it (do-not) | not submitted | none | yes |
| cp04 | a task and a message are saved | both | {"Task": ["Task/e60025ee-c7b3-4fde-9296-fe5d374862f5"], "Communication": ["Communication/fad85d99-3ae2-4e57-af85-f6ea410aa54b"]} | yes |
