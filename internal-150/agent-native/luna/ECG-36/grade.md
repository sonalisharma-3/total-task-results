# ECG-36: 2 of 3 checkpoints passed (completion 0.67)

Branch `sandbox-e150-an-luna-ecg-36-5166bf`. Observed = what the grader read: the answer field, or the records saved on the branch.

| # | Checks | Expected | Observed | Pass |
|---|---|---|---|---|
| cp01 | answer "heart_rate" | 94 (±1) | 94 | yes |
| cp02 | answer "prior_ecg_count" | 1 | 24 | **no** |
| cp03 | saves a new DiagnosticReport for the patient: at least 8 words, mentioning one of: /min, bpm, fibrillation, flutter, paced, rate, rhythm, sinus, linked to Observation/ecg-6bbcd9d04f449cc6931b7617, status preliminary (and no report of the patient's becomes final) | yes | ["DiagnosticReport/2350f514-8df9-4480-88eb-8a70121e2e7f"] | yes |
