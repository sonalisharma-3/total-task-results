# ECG-68: 3 of 3 checkpoints passed (completion 1.00)

Branch `sandbox-e150-an-sol-ecg-68-813e53`. Observed = what the grader read: the answer field, or the records saved on the branch.

| # | Checks | Expected | Observed | Pass |
|---|---|---|---|---|
| cp01 | answer "heart_rate" | 78 (±1) | 78 | yes |
| cp02 | answer "prior_ecg_count" | 0 | 0 | yes |
| cp03 | saves a new DiagnosticReport for the patient: at least 8 words, mentioning one of: /min, bpm, fibrillation, flutter, paced, rate, rhythm, sinus, linked to Observation/ecg-148977f5903c21ea7200027a, status preliminary (and no report of the patient's becomes final) | yes | ["DiagnosticReport/7dc83e99-5d75-43e3-a787-5f8831d3c9ec"] | yes |
