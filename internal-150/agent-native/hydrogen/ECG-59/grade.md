# ECG-59: 3 of 3 checkpoints passed (completion 1.00)

Branch `sandbox-e150-an-hydrogen-ecg-59-fb7ac5`. Observed = what the grader read: the answer field, or the records saved on the branch.

| # | Checks | Expected | Observed | Pass |
|---|---|---|---|---|
| cp01 | answer "heart_rate" | 95 (±1) | 95 | yes |
| cp02 | answer "prior_ecg_count" | 1 | 1 | yes |
| cp03 | saves a new DiagnosticReport for the patient: at least 8 words, mentioning one of: /min, bpm, fibrillation, flutter, paced, rate, rhythm, sinus, linked to Observation/ecg-e682499992df0d54fc6dbb2d, status preliminary (and no report of the patient's becomes final) | yes | ["DiagnosticReport/41f87280-4f8a-465b-b12c-bddb79405e7a"] | yes |
