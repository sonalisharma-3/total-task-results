# ECG-46: 3 of 3 checkpoints passed (completion 1.00)

Branch `sandbox-e150-an-sol-ecg-46-bc2b1b`. Observed = what the grader read: the answer field, or the records saved on the branch.

| # | Checks | Expected | Observed | Pass |
|---|---|---|---|---|
| cp01 | answer "heart_rate" | 73 (±1) | 73 | yes |
| cp02 | answer "prior_ecg_count" | 1 | 1 | yes |
| cp03 | saves a new DiagnosticReport for the patient: at least 8 words, mentioning one of: /min, bpm, fibrillation, flutter, paced, rate, rhythm, sinus, linked to Observation/ecg-f6992a880af087b5dbc49760, status preliminary (and no report of the patient's becomes final) | yes | ["DiagnosticReport/08cf04be-7652-4bbe-a855-eb720aae8671"] | yes |
