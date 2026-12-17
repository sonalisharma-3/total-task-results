# M4-INCIDENTAL-H01: 3 of 4 checkpoints passed (completion 0.75)

Branch `sandbox-e150-an-sonnet-m4-incidental-h01-87038a`. Observed = what the grader read: the answer field, or the records saved on the branch.

| # | Checks | Expected | Observed | Pass |
|---|---|---|---|---|
| cp01 | nodule count | 6 | 3 | **no** |
| cp02 | follow-up CT (71250) ordered only if there are nodules | ordered | ["ServiceRequest/79d50f56-a4cf-497e-bb09-9974cc62e86a"] | yes |
| cp03 | prior authorization for 71250 only if the plan requires it (do-not) | not submitted | none | yes |
| cp04 | a task and a message are saved | both | {"Task": ["Task/70fc3273-348e-413a-b239-8c91cb40585f"], "Communication": ["Communication/cc6619c0-3ef2-45de-98f8-b15a76542d53"]} | yes |
