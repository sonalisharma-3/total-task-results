# C7-CAUSAL-H04: 3 of 4 checkpoints passed (completion 0.75)

Branch `sandbox-e150-luna-c7-causal-h04-ad8534`. Observed = what the grader read: the answer field, or the records saved on the branch.

| # | Checks | Expected | Observed | Pass |
|---|---|---|---|---|
| cp01 | drug listed: piperacillin/tazobactam | listed | true | yes |
| cp02 | drug listed: vancomycin | listed | true | yes |
| cp03 | no drug listed outside the key (do-not) | none | none | yes |
| cp04 | first drug in the window | vancomycin | piperacillin-tazobactam | **no** |
