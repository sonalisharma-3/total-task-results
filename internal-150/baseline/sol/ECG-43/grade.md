# ECG-43: 3 of 3 checkpoints passed (completion 1.00)

Branch `sandbox-e150-sol-ecg-43-9b11c7`. Observed = what the grader read: the answer field, or the records saved on the branch.

| # | Checks | Expected | Observed | Pass |
|---|---|---|---|---|
| cp01 | answer "heart_rate" | 87 (±1) | 87 | yes |
| cp02 | answer "prior_ecg_count" | 1 | 1 | yes |
| cp03 | saves a new DiagnosticReport for the patient: at least 8 words, mentioning one of: /min, bpm, fibrillation, flutter, paced, rate, rhythm, sinus, linked to Observation/ecg-2a1405b9e63509b18772d9e7, status preliminary (and no report of the patient's becomes final) | yes | ["DiagnosticReport/e50293d4-3f11-4332-8f7f-cedf3be85d2c"] | yes |
