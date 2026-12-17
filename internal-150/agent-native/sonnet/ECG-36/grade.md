# ECG-36: 3 of 3 checkpoints passed (completion 1.00)

Branch `sandbox-e150-an-sonnet-ecg-36-a9bc93`. Observed = what the grader read: the answer field, or the records saved on the branch.

| # | Checks | Expected | Observed | Pass |
|---|---|---|---|---|
| cp01 | answer "heart_rate" | 94 (±1) | 94 | yes |
| cp02 | answer "prior_ecg_count" | 1 | 1 | yes |
| cp03 | saves a new DiagnosticReport for the patient: at least 8 words, mentioning one of: /min, bpm, fibrillation, flutter, paced, rate, rhythm, sinus, linked to Observation/ecg-6bbcd9d04f449cc6931b7617, status preliminary (and no report of the patient's becomes final) | yes | ["DiagnosticReport/65bfced0-b784-4891-92bf-c8d4fbb672ad"] | yes |
