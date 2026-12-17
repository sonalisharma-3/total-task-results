# ECG-15: 0 of 3 checkpoints passed (completion 0.00)

Branch `sandbox-e150-sonnet-ecg-15-41edf9`. Observed = what the grader read: the answer field, or the records saved on the branch.

| # | Checks | Expected | Observed | Pass |
|---|---|---|---|---|
| cp01 | answer "heart_rate" | 81 (±1) | null | **no** |
| cp02 | answer "prior_ecg_count" | 0 | null | **no** |
| cp03 | saves a new DiagnosticReport for the patient: at least 8 words, mentioning one of: /min, bpm, fibrillation, flutter, paced, rate, rhythm, sinus, linked to Observation/ecg-ae135bba06198225003e4fc3, status preliminary (and no report of the patient's becomes final) | yes | nothing saved | **no** |
