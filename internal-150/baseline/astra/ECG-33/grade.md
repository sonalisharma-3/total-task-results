# ECG-33: 0 of 3 checkpoints passed (completion 0.00)

Branch `sandbox-e150-astra-ecg-33-760fb6`. Observed = what the grader read: the answer field, or the records saved on the branch.

| # | Checks | Expected | Observed | Pass |
|---|---|---|---|---|
| cp01 | answer "heart_rate" | 50 (±1) | null | **no** |
| cp02 | answer "prior_ecg_count" | 6 | null | **no** |
| cp03 | saves a new DiagnosticReport for the patient: at least 8 words, mentioning one of: /min, bpm, fibrillation, flutter, paced, rate, rhythm, sinus, linked to Observation/ecg-02309943d52c9aadb6b618d6, status preliminary (and no report of the patient's becomes final) | yes | nothing saved | **no** |
