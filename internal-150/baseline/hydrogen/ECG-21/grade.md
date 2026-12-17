# ECG-21: 0 of 3 checkpoints passed (completion 0.00)

Branch `sandbox-e150-hydrogen-ecg-21-325c2c`. Observed = what the grader read: the answer field, or the records saved on the branch.

| # | Checks | Expected | Observed | Pass |
|---|---|---|---|---|
| cp01 | answer "heart_rate" | 96 (±1) | null | **no** |
| cp02 | answer "prior_ecg_count" | 2 | null | **no** |
| cp03 | saves a new DiagnosticReport for the patient: at least 8 words, mentioning one of: /min, bpm, fibrillation, flutter, paced, rate, rhythm, sinus, linked to Observation/ecg-34e482beb8b8d3c675fe023f, status preliminary (and no report of the patient's becomes final) | yes | nothing saved | **no** |
