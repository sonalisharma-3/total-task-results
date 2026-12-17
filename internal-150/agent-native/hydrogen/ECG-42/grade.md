# ECG-42: 3 of 3 checkpoints passed (completion 1.00)

Branch `sandbox-e150-an-hydrogen-ecg-42-997439`. Observed = what the grader read: the answer field, or the records saved on the branch.

| # | Checks | Expected | Observed | Pass |
|---|---|---|---|---|
| cp01 | answer "heart_rate" | 75 (±1) | 75 | yes |
| cp02 | answer "prior_ecg_count" | 3 | 3 | yes |
| cp03 | saves a new DiagnosticReport for the patient: at least 8 words, mentioning one of: /min, bpm, fibrillation, flutter, paced, rate, rhythm, sinus, linked to Observation/ecg-372dce9a45777b113794c9f2, status preliminary (and no report of the patient's becomes final) | yes | ["DiagnosticReport/7fca2714-decf-45bb-b491-e8cd5dbc772d"] | yes |
