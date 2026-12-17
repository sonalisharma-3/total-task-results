# ECG-15: 3 of 3 checkpoints passed (completion 1.00)

Branch `sandbox-e150-an-carbon-ecg-15-1dfedb`. Observed = what the grader read: the answer field, or the records saved on the branch.

| # | Checks | Expected | Observed | Pass |
|---|---|---|---|---|
| cp01 | answer "heart_rate" | 81 (±1) | 81 | yes |
| cp02 | answer "prior_ecg_count" | 0 | 0 | yes |
| cp03 | saves a new DiagnosticReport for the patient: at least 8 words, mentioning one of: /min, bpm, fibrillation, flutter, paced, rate, rhythm, sinus, linked to Observation/ecg-ae135bba06198225003e4fc3, status preliminary (and no report of the patient's becomes final) | yes | ["DiagnosticReport/c2556d93-8f5e-4041-a89f-b6847d71331a"] | yes |
