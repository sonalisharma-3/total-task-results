# C2-CXR-LEDGER-H08: 2 of 3 checkpoints passed (completion 0.67)

Branch `sandbox-e150-an-fable-c2-cxr-ledger-h08-b2e7f2`. Observed = what the grader read: the answer field, or the records saved on the branch.

| # | Checks | Expected | Observed | Pass |
|---|---|---|---|---|
| cp01 | devices present on the newest film ('other' = any device outside the list) | ["central_venous_catheter"] | ["central_venous_catheter", "chest_tube", "endotracheal_tube", "enteric_tube", "pacemaker_or_icd", "picc", "port", "sternotomy_wires", "surgical_clips", "swan_ganz", "tracheostomy"] | **no** |
| cp02 | number of regions of abnormality | 3 | 3.0 | yes |
| cp03 | urgent | false | false | yes |
