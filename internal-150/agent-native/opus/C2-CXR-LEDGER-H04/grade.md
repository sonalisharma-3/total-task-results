# C2-CXR-LEDGER-H04: 1 of 3 checkpoints passed (completion 0.33)

Branch `sandbox-e150-an-opus-c2-cxr-ledger-h04-c5904e`. Observed = what the grader read: the answer field, or the records saved on the branch.

| # | Checks | Expected | Observed | Pass |
|---|---|---|---|---|
| cp01 | devices present on the newest film ('other' = any device outside the list) | ["surgical_clips"] | ["central_venous_catheter", "chest_tube", "endotracheal_tube", "enteric_tube", "pacemaker_or_icd", "picc", "port", "sternotomy_wires", "surgical_clips", "swan_ganz", "tracheostomy"] | **no** |
| cp02 | number of regions of abnormality | 1 | 3.0 | **no** |
| cp03 | urgent | false | false | yes |
