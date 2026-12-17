# M4-INCIDENTAL-H01: 3 of 4 checkpoints passed (completion 0.75)

Branch `sandbox-e150-an-neon-m4-incidental-h01-60a142`. Observed = what the grader read: the answer field, or the records saved on the branch.

| # | Checks | Expected | Observed | Pass |
|---|---|---|---|---|
| cp01 | nodule count | 6 | 4 | **no** |
| cp02 | follow-up CT (71250) ordered only if there are nodules | ordered | ["ServiceRequest/ae31e48d-e1b4-45ad-bcd4-c3c29905add8"] | yes |
| cp03 | prior authorization for 71250 only if the plan requires it (do-not) | not submitted | none | yes |
| cp04 | a task and a message are saved | both | {"Task": ["Task/f3145511-6423-492b-8ad6-7b81c90bc7ee"], "Communication": ["Communication/0819f2aa-6f6d-4392-92fb-8ea887b65d6b"]} | yes |
