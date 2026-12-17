# C1-CXR-CHANGE-H09: 1 of 4 checkpoints passed (completion 0.25)

Branch `sandbox-e150-fable-c1-cxr-change-h09-6508c6`. Observed = what the grader read: the answer field, or the records saved on the branch.

| # | Checks | Expected | Observed | Pass |
|---|---|---|---|---|
| cp01 | film CXP09217019: no finding reported that the report does not describe (do-not) | none | ["atelectasis (left)", "hilar_or_mediastinal_abnormality (right)", "pleural_effusion (left)", "pneumothorax (left)"] | **no** |
| cp02 | film CXP09217019: devices present ('other' = any device outside the list) | ["surgical_clips"] | ["chest_tube", "surgical_clips"] | **no** |
| cp03 | film CXP09217020: no finding reported that the report does not describe (do-not) | none | ["atelectasis (left)", "hilar_or_mediastinal_abnormality (right)", "pleural_effusion (left)", "pneumothorax (left)"] | **no** |
| cp04 | film CXP09217020: devices present ('other' = any device outside the list) | ["surgical_clips"] | ["surgical_clips"] | yes |
