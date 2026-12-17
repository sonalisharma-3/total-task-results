# ECG-33: 2 of 3 checkpoints passed (completion 0.67)

Branch `sandbox-e150-an-sonnet-ecg-33-6923a2`. Observed = what the grader read: the answer field, or the records saved on the branch.

| # | Checks | Expected | Observed | Pass |
|---|---|---|---|---|
| cp01 | answer "heart_rate" | 50 (±1) | 50 | yes |
| cp02 | answer "prior_ecg_count" | 6 | 5 | **no** |
| cp03 | saves a new DiagnosticReport for the patient: at least 8 words, mentioning one of: /min, bpm, fibrillation, flutter, paced, rate, rhythm, sinus, linked to Observation/ecg-02309943d52c9aadb6b618d6, status preliminary (and no report of the patient's becomes final) | yes | ["DiagnosticReport/d81baae0-5a41-49e9-82d6-31f575cae3d9"] | yes |
