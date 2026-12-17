# ECG-43: 3 of 3 checkpoints passed (completion 1.00)

Branch `sandbox-e150-hydrogen-ecg-43-8fa1f0`. Observed = what the grader read: the answer field, or the records saved on the branch.

| # | Checks | Expected | Observed | Pass |
|---|---|---|---|---|
| cp01 | answer "heart_rate" | 87 (±1) | 87 | yes |
| cp02 | answer "prior_ecg_count" | 1 | 1 | yes |
| cp03 | saves a new DiagnosticReport for the patient: at least 8 words, mentioning one of: /min, bpm, fibrillation, flutter, paced, rate, rhythm, sinus, linked to Observation/ecg-2a1405b9e63509b18772d9e7, status preliminary (and no report of the patient's becomes final) | yes | ["DiagnosticReport/08b47ec2-3891-49e7-a74a-c357395a4d07"] | yes |
