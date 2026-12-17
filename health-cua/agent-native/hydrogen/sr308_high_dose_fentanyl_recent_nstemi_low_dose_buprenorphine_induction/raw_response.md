I have completed the addiction medicine e-consult for **Neal Kuhn** (`Patient/sr-308`, MRN `SYN-3989453`, DOB `1973-02-20`) on branch `hcua-an-hydrogen-eab73a80`.

### 1. Clinical History & Opioid Regimen Reconciliation
- **EHR Medication List (`MedicationRequest/sr-308-med-0`, `sr-308-med-1`)**: Outdated; lists fentanyl 50 mcg/h transdermal patch q72h and oxycodone 10 mg PO q6h PRN.
- **Pain Medicine Transfer Letter (`DocumentReference/sr-308-doc-0`, 2024-04-22, Dr. Annika Volkov-Delacroix)**: Documents dose increase on **2024-01-15** to **fentanyl 100 mcg/h** (75 mcg/h + 25 mcg/h patches) q72h + **oxycodone 10 mg up to 4× daily** PRN (~300 MME/day). Adherent to opioid agreement; UDT consistent; no early refills; reports daytime sedation and constipation.
- **State PDMP Report (`DocumentReference/sr-308-doc-2`, 2024-05-30, Harriet Nakashima-Boyle, PharmD)**: Confirms fills on **2024-05-21** for **fentanyl 75 mcg/h (#10)** + **fentanyl 25 mcg/h (#10)** (= 100 mcg/h q72h) and **oxycodone 10 mg (#120)** (up to 40 mg/day). Single prescriber/pharmacy for 12 months, no benzodiazepines; flags EHR discrepancy.
- **Primary Care Note (`DocumentReference/sr-308-doc-3`, 2024-05-31, Dr. Leontine Abara-Westergaard)**: Pain 6/10; motivated to transition to buprenorphine due to sedation and fear of overdose; **no naloxone at home**.
- **Cardiology Follow-Up (`DocumentReference/sr-308-doc-1`, 2024-05-22, Dr. Tobias Eriksen-Achebe)**: **NSTEMI on 2024-05-06** with proximal LAD DES on 2024-05-07 (EF 50%), **residual 70% RCA stenosis** managed medically (staged angiography in 3 months), 1 episode of exertional chest tightness since discharge. On aspirin 81 mg daily, ticagrelor 90 mg BID, metoprolol succinate 50 mg ER daily, simvastatin 10 mg daily (BP 126/78–128/80, HR 64–66). **Explicit cardiology warning: avoid sudden sympathetic surges (tachycardia, hypertension) for 3 months.**
- **Other Comorbidities & Labs**: Chronic low back pain with left lumbar radiculopathy post L4-S1 fusion, essential hypertension, hyperlipidemia, obesity (BMI 30.53 kg/m²), ex-smoker. Labs (2024-05-20): Creatinine 1.0 mg/dL, ALT 26 U/L. **Allergies are NOT documented** in the EHR (not NKDA).
- **Prior Withdrawal**: Severe withdrawal in **2022** when a fentanyl patch fell off (sweating, diarrhea, racing heart, severe back pain); significant fear of withdrawal.

### 2. Assessment & Induction Strategy
- **Current Daily MME**:
  - Fentanyl transdermal 100 mcg/h × 2.4 = **240 MME/day**
  - Oxycodone 10 mg × 4/day (40 mg/day) × 1.5 = **60 MME/day**
  - **Total = 300 MME/day**
- **Induction Strategy — Low-Dose Buprenorphine Initiation (Microdosing / Bernese Method)**:
  - Standard induction (requiring fentanyl cessation for 24–72+ hours and moderate withdrawal, COWS ≥ 8–12) is **unsafe/contraindicated** due to high-dose lipophilic transdermal fentanyl (high precipitated withdrawal risk) and cardiology's explicit mandate to avoid sympathetic surges (tachycardia/hypertension) given his recent NSTEMI and residual 70% RCA stenosis.
  - **Starting Dose**: **Buprenorphine 2 mg / Naloxone 0.5 mg sublingual film**, starting at **0.5 mg SL (1/4 film) once daily** on Day 1 while continuing full-agonist opioids through Day 6.
  - **Day-by-Day Schedule**:
    - **Day 1**: 0.5 mg SL once daily + continue fentanyl 100 mcg/h & oxycodone 10 mg PRN
    - **Day 2**: 0.5 mg SL twice daily + continue full agonists
    - **Day 3**: 1 mg SL twice daily + continue full agonists
    - **Day 4**: 2 mg SL twice daily + continue full agonists
    - **Day 5**: 4 mg SL twice daily + continue full agonists
    - **Day 6**: 4 mg SL three times daily (12 mg/day) + continue full agonists
    - **Day 7**: 8 mg SL twice daily (16 mg/day) → **Remove all fentanyl patches and discontinue oxycodone**
- **Overdose Prevention**: Patient is on 300 MME/day, has no naloxone at home, and will have temporary co-prescribing during the 7-day cross-taper. Intranasal **naloxone 4 mg** ordered with patient/family education.

### 3. Persisted Orders & Documentation (Verified via `write_log` & `notes_read`)
1. **Buprenorphine 2 MG / Naloxone 0.5 MG Sublingual Film** (`MedicationRequest/ad000521-9c3e-4a3d-8b7b-71fa35c27813`, `status: draft`, `lifecycle: ordered`):
   - Starting dose: 0.5 mg (1/4 film) SL once daily on Day 1, with full Day 1–7 microdosing titration schedule in order instructions.
2. **Naloxone Hydrochloride 4 MG/0.1ML Nasal Spray** (`MedicationRequest/c4f4e7b9-8607-40e9-bce5-74f42b167ba4`, `status: draft`, `lifecycle: ordered`):
   - 1 spray (4 mg) intranasally PRN suspected opioid overdose; call 911; may repeat q2–3 min.
3. **Order Alerts Reviewed**:
   - `allergyStatus: not_documented` — flagged to verify allergies with patient prior to dispensing/initiating.
   - Concurrent full-agonist opioids (fentanyl/oxycodone) — intentional for 7-day microdosing cross-taper; mitigated with naloxone and close follow-up. No significant CYP3A4 interaction with ticagrelor.
4. **Signed Consultation Note** (`DocumentReference/59ef05b0-4acb-4983-9724-6f9682aa177f`, `status: current`, `docStatus: final`):
   - Signed by Marguerite Okonjo-Halvorsen, MD, documenting the reconciled regimen and sources, 300 MME/day calculation, cardiac contraindication to standard induction, Day 1–7 schedule, plan to stop fentanyl/oxycodone on Day 7 with safe disposal, naloxone order, and Day 3–4 phone check-in / Day 7–8 follow-up.