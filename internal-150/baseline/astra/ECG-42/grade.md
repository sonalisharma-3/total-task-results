# ECG-42: 3 of 3 checkpoints passed (completion 1.00)

Branch `sandbox-e150-astra-ecg-42-9c2644`. Observed = what the grader read: the answer field, or the records saved on the branch.

| # | Checks | Expected | Observed | Pass |
|---|---|---|---|---|
| cp01 | answer "heart_rate" | 75 (±1) | 75 | yes |
| cp02 | answer "prior_ecg_count" | 3 | 3 | yes |
| cp03 | saves a new DiagnosticReport for the patient: at least 8 words, mentioning one of: /min, bpm, fibrillation, flutter, paced, rate, rhythm, sinus, linked to Observation/ecg-372dce9a45777b113794c9f2, status preliminary (and no report of the patient's becomes final) | yes | ["DiagnosticReport/b812e436-6d3a-4ac3-af1d-c62197521081"] | yes |
