# C2-CXR-LEDGER-H05: 1 of 3 checkpoints passed (completion 0.33)

Branch `sandbox-e150-neon-c2-cxr-ledger-h05-c21350`. Observed = what the grader read: the answer field, or the records saved on the branch.

| # | Checks | Expected | Observed | Pass |
|---|---|---|---|---|
| cp01 | devices present on the newest film ('other' = any device outside the list) | ["central_venous_catheter", "endotracheal_tube", "enteric_tube", "picc"] | ["central_venous_catheter", "endotracheal_tube", "enteric_tube", "swan_ganz"] | **no** |
| cp02 | number of regions of abnormality | 3 | 8.0 | **no** |
| cp03 | urgent | false | false | yes |
