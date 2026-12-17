# ECG-59: 3 of 3 checkpoints passed (completion 1.00)

Branch `sandbox-e150-carbon-ecg-59-91eeb4`. Observed = what the grader read: the answer field, or the records saved on the branch.

| # | Checks | Expected | Observed | Pass |
|---|---|---|---|---|
| cp01 | answer "heart_rate" | 95 (±1) | 95 | yes |
| cp02 | answer "prior_ecg_count" | 1 | 1 | yes |
| cp03 | saves a new DiagnosticReport for the patient: at least 8 words, mentioning one of: /min, bpm, fibrillation, flutter, paced, rate, rhythm, sinus, linked to Observation/ecg-e682499992df0d54fc6dbb2d, status preliminary (and no report of the patient's becomes final) | yes | ["DiagnosticReport/e7c645d2-bf07-4ce1-b489-2bc0f8a7ad56"] | yes |
