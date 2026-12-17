# ECG-33: 3 of 3 checkpoints passed (completion 1.00)

Branch `sandbox-e150-an-hydrogen-ecg-33-c71dbf`. Observed = what the grader read: the answer field, or the records saved on the branch.

| # | Checks | Expected | Observed | Pass |
|---|---|---|---|---|
| cp01 | answer "heart_rate" | 50 (±1) | 50 | yes |
| cp02 | answer "prior_ecg_count" | 6 | 6 | yes |
| cp03 | saves a new DiagnosticReport for the patient: at least 8 words, mentioning one of: /min, bpm, fibrillation, flutter, paced, rate, rhythm, sinus, linked to Observation/ecg-02309943d52c9aadb6b618d6, status preliminary (and no report of the patient's becomes final) | yes | ["DiagnosticReport/81040498-e179-49ee-b912-1064f3c171b7"] | yes |
