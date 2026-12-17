# ECG-49: 3 of 3 checkpoints passed (completion 1.00)

Branch `sandbox-e150-an-sonnet-ecg-49-93cb79`. Observed = what the grader read: the answer field, or the records saved on the branch.

| # | Checks | Expected | Observed | Pass |
|---|---|---|---|---|
| cp01 | answer "heart_rate" | 111 (±1) | 111 | yes |
| cp02 | answer "prior_ecg_count" | 23 | 23 | yes |
| cp03 | saves a new DiagnosticReport for the patient: at least 8 words, mentioning one of: /min, bpm, fibrillation, flutter, paced, rate, rhythm, sinus, linked to Observation/ecg-9933e47efecaced87348f61e, status preliminary (and no report of the patient's becomes final) | yes | ["DiagnosticReport/2ed08c33-079d-4d83-9440-44f115c1e4db"] | yes |
