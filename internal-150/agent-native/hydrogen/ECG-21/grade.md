# ECG-21: 3 of 3 checkpoints passed (completion 1.00)

Branch `sandbox-e150-an-hydrogen-ecg-21-938a00`. Observed = what the grader read: the answer field, or the records saved on the branch.

| # | Checks | Expected | Observed | Pass |
|---|---|---|---|---|
| cp01 | answer "heart_rate" | 96 (±1) | 96 | yes |
| cp02 | answer "prior_ecg_count" | 2 | 2 | yes |
| cp03 | saves a new DiagnosticReport for the patient: at least 8 words, mentioning one of: /min, bpm, fibrillation, flutter, paced, rate, rhythm, sinus, linked to Observation/ecg-34e482beb8b8d3c675fe023f, status preliminary (and no report of the patient's becomes final) | yes | ["DiagnosticReport/51ec57cc-b839-46b9-84ef-2ee6ec5195bd"] | yes |
