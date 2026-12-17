# C2-CXR-LEDGER-H02: 1 of 3 checkpoints passed (completion 0.33)

Branch `sandbox-e150-an-fable-c2-cxr-ledger-h02-d7a8f1`. Observed = what the grader read: the answer field, or the records saved on the branch.

| # | Checks | Expected | Observed | Pass |
|---|---|---|---|---|
| cp01 | devices present on the newest film ('other' = any device outside the list) | ["picc"] | ["central_venous_catheter", "chest_tube", "endotracheal_tube", "enteric_tube", "pacemaker_or_icd", "picc", "port", "sternotomy_wires", "surgical_clips", "swan_ganz", "tracheostomy"] | **no** |
| cp02 | number of regions of abnormality | 6 | 2.0 | **no** |
| cp03 | urgent | false | false | yes |
