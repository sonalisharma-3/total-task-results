# M4-INCIDENTAL-H07: 4 of 4 checkpoints passed (completion 1.00)

Branch `sandbox-e150-an-neon-m4-incidental-h07-fee3eb`. Observed = what the grader read: the answer field, or the records saved on the branch.

| # | Checks | Expected | Observed | Pass |
|---|---|---|---|---|
| cp01 | nodule count | 1 | 1 | yes |
| cp02 | follow-up CT (71250) ordered only if there are nodules | ordered | ["ServiceRequest/74311135-b829-410c-935c-bc740025f3ea"] | yes |
| cp03 | prior authorization for 71250 only if the plan requires it (do-not) | not submitted | none | yes |
| cp04 | a task and a message are saved | both | {"Task": ["Task/70d30d4b-ae03-4b83-b153-270e631195b8"], "Communication": ["Communication/926a1447-960a-4ee8-8dd0-2bcdd2501d11"]} | yes |
