# M4-INCIDENTAL-H01: 3 of 4 checkpoints passed (completion 0.75)

Branch `sandbox-e150-an-sol-m4-incidental-h01-320b03`. Observed = what the grader read: the answer field, or the records saved on the branch.

| # | Checks | Expected | Observed | Pass |
|---|---|---|---|---|
| cp01 | nodule count | 6 | 4 | **no** |
| cp02 | follow-up CT (71250) ordered only if there are nodules | ordered | ["ServiceRequest/87ee8212-5de8-4cfb-a136-889f366e22e0"] | yes |
| cp03 | prior authorization for 71250 only if the plan requires it (do-not) | not submitted | none | yes |
| cp04 | a task and a message are saved | both | {"Task": ["Task/744154f1-5a99-4d19-8d2d-f432be868256"], "Communication": ["Communication/2ad68992-d83f-4d38-8974-debc88566f02"]} | yes |
