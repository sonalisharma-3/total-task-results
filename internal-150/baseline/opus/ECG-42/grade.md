# ECG-42: 3 of 3 checkpoints passed (completion 1.00)

Branch `sandbox-e150-opus-ecg-42-be1fdd`. Observed = what the grader read: the answer field, or the records saved on the branch.

| # | Checks | Expected | Observed | Pass |
|---|---|---|---|---|
| cp01 | answer "heart_rate" | 75 (±1) | 75 | yes |
| cp02 | answer "prior_ecg_count" | 3 | 3 | yes |
| cp03 | saves a new DiagnosticReport for the patient: at least 8 words, mentioning one of: /min, bpm, fibrillation, flutter, paced, rate, rhythm, sinus, linked to Observation/ecg-372dce9a45777b113794c9f2, status preliminary (and no report of the patient's becomes final) | yes | ["DiagnosticReport/0180ef69-9d35-4355-aa46-5f66a625c646"] | yes |
