# C2-CXR-LEDGER-H05: 1 of 3 checkpoints passed (completion 0.33)

Branch `sandbox-e150-an-luna-c2-cxr-ledger-h05-a33ac2`. Observed = what the grader read: the answer field, or the records saved on the branch.

| # | Checks | Expected | Observed | Pass |
|---|---|---|---|---|
| cp01 | devices present on the newest film ('other' = any device outside the list) | ["central_venous_catheter", "endotracheal_tube", "enteric_tube", "picc"] | ["central_venous_catheter", "chest_tube", "endotracheal_tube", "enteric_tube", "pacemaker_or_icd", "picc", "swan_ganz"] | **no** |
| cp02 | number of regions of abnormality | 3 | 6.0 | **no** |
| cp03 | urgent | false | false | yes |
