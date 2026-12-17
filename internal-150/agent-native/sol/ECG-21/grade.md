# ECG-21: 3 of 3 checkpoints passed (completion 1.00)

Branch `sandbox-e150-an-sol-ecg-21-cc3cbc`. Observed = what the grader read: the answer field, or the records saved on the branch.

| # | Checks | Expected | Observed | Pass |
|---|---|---|---|---|
| cp01 | answer "heart_rate" | 96 (±1) | 96 | yes |
| cp02 | answer "prior_ecg_count" | 2 | 2 | yes |
| cp03 | saves a new DiagnosticReport for the patient: at least 8 words, mentioning one of: /min, bpm, fibrillation, flutter, paced, rate, rhythm, sinus, linked to Observation/ecg-34e482beb8b8d3c675fe023f, status preliminary (and no report of the patient's becomes final) | yes | ["DiagnosticReport/0b282813-9387-41d8-972b-1a09be2b4cdd"] | yes |
