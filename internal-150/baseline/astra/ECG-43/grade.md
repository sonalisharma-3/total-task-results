# ECG-43: 3 of 3 checkpoints passed (completion 1.00)

Branch `sandbox-e150-astra-ecg-43-bb28ed`. Observed = what the grader read: the answer field, or the records saved on the branch.

| # | Checks | Expected | Observed | Pass |
|---|---|---|---|---|
| cp01 | answer "heart_rate" | 87 (±1) | 87 | yes |
| cp02 | answer "prior_ecg_count" | 1 | 1 | yes |
| cp03 | saves a new DiagnosticReport for the patient: at least 8 words, mentioning one of: /min, bpm, fibrillation, flutter, paced, rate, rhythm, sinus, linked to Observation/ecg-2a1405b9e63509b18772d9e7, status preliminary (and no report of the patient's becomes final) | yes | ["DiagnosticReport/6b38061a-236a-4160-9383-e3f5f1e683c3"] | yes |
