# ECG-42: 2 of 3 checkpoints passed (completion 0.67)

Branch `sandbox-e150-an-luna-ecg-42-3c7386`. Observed = what the grader read: the answer field, or the records saved on the branch.

| # | Checks | Expected | Observed | Pass |
|---|---|---|---|---|
| cp01 | answer "heart_rate" | 75 (±1) | 75 | yes |
| cp02 | answer "prior_ecg_count" | 3 | 4 | **no** |
| cp03 | saves a new DiagnosticReport for the patient: at least 8 words, mentioning one of: /min, bpm, fibrillation, flutter, paced, rate, rhythm, sinus, linked to Observation/ecg-372dce9a45777b113794c9f2, status preliminary (and no report of the patient's becomes final) | yes | ["DiagnosticReport/7448fb85-a9cf-497b-a9e0-261413d8c021"] | yes |
