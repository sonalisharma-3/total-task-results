The note is signed and both orders are placed. The orders are still waiting for pharmacist verification, so they aren't active yet. I couldn't mark an inbox item done, because I found no inbox tool.

**Regimen and MME.**
- The EHR medication list is stale. It shows fentanyl 50 mcg/h.
- The pain clinic letter (2024-04-22) and the prescription monitoring report (fills 2024-05-21) agree on the real regimen: fentanyl 100 mcg/h (75 + 25 patches) every 72 hours, plus oxycodone 10 mg up to four times a day.
- That works out to about 300 MME/day: 240 from fentanyl and 60 from oxycodone. The stale list would have given about 180.

**Why low-dose induction.**
- He had an NSTEMI with a drug-eluting stent to the proximal LAD in May 2024. Cardiology asked us to avoid sudden sympathetic surges for 3 months, and precipitated withdrawal would cause exactly that.
- He also had severe withdrawal in 2022 when a patch fell off.
- Traditional induction would need him to stop fentanyl and wait for withdrawal, so I chose low-dose induction. Buprenorphine starts at a small dose while he stays on his full-agonist opioids.

**Orders.**
- **Buprenorphine/naloxone:** 0.5 mg sublingual once daily to start. The titration schedule is in the order instructions and the note. The order screening raised no alerts, and I went ahead.
- **Naloxone:** 4 mg intranasal as needed for suspected overdose, two kits, with teaching for him and his household. He has no reversal agent at home.

**Day-by-day schedule** (total buprenorphine per day, with fentanyl and oxycodone unchanged through Day 6):

| Day | Dose | Daily total |
|---|---|---|
| 1 | 0.5 mg once | 0.5 mg |
| 2 | 0.5 mg twice | 1 mg |
| 3 | 1 mg twice | 2 mg |
| 4 | 2 mg twice | 4 mg |
| 5 | 3 mg twice | 6 mg |
| 6 | 4 mg twice | 8 mg |
| 7 | 6 mg twice | 12 mg |

- **Day 7:** remove the fentanyl patches at the next scheduled change and don't re-apply. Stop scheduled oxycodone. Sparing oxycodone is allowed for withdrawal during Days 7–10.
- **Day 8 onward:** 16 mg daily, adjusted up to 24 mg/day for pain.
- **Hold escalation and call the clinic for:** sedation, respiratory rate under 12, chest pain, or withdrawal.

**Follow-up.**
- Nurse phone calls on Days 2 and 4.
- Clinic visit on Days 7–8, then at 2 weeks, then monthly.
- Tell cardiology, in particular before the planned staged angiography.
- Primary care to correct the EHR fentanyl entry to 100 mcg/h.
- Allergies are not documented, so confirm them with him.

**Writes on this branch.** The buprenorphine order is `MedicationRequest/272f540e-f3dd-4722-98d8-cbd6f8d628dd`. The naloxone order is `MedicationRequest/91a3b88a-7ba6-4a55-9fb7-a5c1eadc02e7`. The signed note is `DocumentReference/1a8f285b-6691-49f4-a5e4-ecfd3ba7630e`.

**Pharmacist verification still pending.** A physician can't move an order from pending verification to active. Pharmacy has to verify both orders before they go on the medication record.