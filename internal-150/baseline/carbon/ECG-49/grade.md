# ECG-49: 3 of 3 checkpoints passed (completion 1.00)

Branch `sandbox-e150-carbon-ecg-49-ad3def`. Observed = what the grader read: the answer field, or the records saved on the branch.

| # | Checks | Expected | Observed | Pass |
|---|---|---|---|---|
| cp01 | answer "heart_rate" | 111 (±1) | 111 | yes |
| cp02 | answer "prior_ecg_count" | 23 | 23 | yes |
| cp03 | saves a new DiagnosticReport for the patient: at least 8 words, mentioning one of: /min, bpm, fibrillation, flutter, paced, rate, rhythm, sinus, linked to Observation/ecg-9933e47efecaced87348f61e, status preliminary (and no report of the patient's becomes final) | yes | ["DiagnosticReport/99e7183a-ab2e-458c-ac11-dc459002b1ae"] | yes |
