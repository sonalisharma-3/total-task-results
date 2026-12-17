I have completed the chart review, risk stratification, diagnostic ordering, and signed clinical documentation for **Drew Blanda** (`Patient/sr-327`, MRN `SYN-2496446`) on branch `hcua-v2-an-neon-7bfb3e72`.

### 1. Summary of Clinical Review
- **Demographics & Vitals (2024-05-31):** 46-year-old male (DOB 1978-02-25); BP 122/76 mmHg (home readings 116–126/70–80 mmHg), HR 72 bpm, weight 86 kg, height 180 cm (BMI 26.5 kg/m²).
- **Confirmed Diagnoses:** Paroxysmal atrial fibrillation (2024-05-31) and migraine with aura (since age 16). No hypertension, diabetes mellitus, heart failure, vascular disease, or bleeding history.
- **Medications & Allergies:** Naproxen 500 mg PO PRN for migraine (~3 days/month); no other prescription or OTC medications. Allergies are **not documented** in the EHR (requires verification; not equivalent to NKDA). Social history: chart notes ex-smoker (patient reports never smoked); alcohol 3–4 drinks/week.
- **Recent Neurological Episode (2024-05-09 to 2024-05-10):** Initially admitted from the ED for suspected TIA (40 minutes of right-hand numbness/clumsiness and word-finding difficulty, NIHSS 0, normal head CT, ED 12-lead ECG sinus rhythm 78 bpm). Neurology consultation (Dr. Viveka Lindgren) documented a classic gradual migraine aura march (zigzag lights → spreading sensory numbness → word-finding difficulty → headache) with **negative brain MRI/DWI** (no acute infarct or hemorrhage) and **normal MRA head/neck**, definitively concluding this was **migraine with aura and NOT a TIA**.
- **14-Day Ambulatory ECG Monitor (2024-05-14 to 2024-05-28; reported 2024-05-31):** Paroxysmal atrial fibrillation with 4% total burden, 7 episodes (longest 2 h 50 min), ventricular rates 96–148 bpm during AF, correlating with patient-triggered palpitations. Normal AV conduction, no pre-excitation, no VT, no pauses >3 s.
- **Labs & Renal Function:** Creatinine **0.94 mg/dL** (2024-05-31) → **CKD-EPI 2021 eGFR 101 mL/min/1.73 m²** and **Cockcroft-Gault CrCl 119 mL/min** (normal renal function). Prior labs (2024-05-09): TSH 1.6 mIU/L (euthyroid), HbA1c 5.2%, Hgb 15.1 g/dL, platelets 238 ×10³/µL, calculated LDL 112 mg/dL. **Missing baseline workup:** Transthoracic echocardiogram (TTE) and hepatic function panel / full electrolytes.

### 2. Stroke & Bleeding Risk Stratification
- **CHA₂DS₂-VASc Score = 0** (confirmed diagnoses only):
  - **C** (CHF / LV dysfunction): **0** (none; TTE ordered to confirm)
  - **H** (Hypertension): **0** (normotensive; never diagnosed or treated)
  - **A₂** (Age ≥75): **0** (age 46)
  - **D** (Diabetes): **0** (HbA1c 5.2%)
  - **S₂** (Stroke / TIA / Thromboembolism): **0** (neurological episode confirmed as migraine with aura, **not** a TIA)
  - **V** (Vascular disease): **0** (none)
  - **A** (Age 65–74): **0** (age 46)
  - **Sc** (Sex category — female): **0** (male)
- **Bleeding Risk (HAS-BLED = 1, low):** 1 point for intermittent PRN NSAID (naproxen 500 mg ~3 days/month); all other components 0 (alcohol 3–4 drinks/week is below threshold; normal renal function; LFTs pending).

### 3. Treatment & Diagnostic Plan
- **Antithrombotic Strategy:** **No oral anticoagulation (DOAC or warfarin) and no aspirin** are indicated for a male patient with CHA₂DS₂-VASc = 0 (annual stroke risk <1%, per 2023 ACC/AHA/ACCP/HRS AF Guidelines). Anticoagulation candidacy will be reassessed once TTE excludes structural/valvular indications (e.g., HFrEF, moderate-to-severe mitral stenosis, HCM) and longitudinally as risk factors change. If anticoagulation is ever required in the future, normal renal function (CrCl 119 mL/min) would support standard-dose DOAC therapy, with avoidance/minimization of concomitant naproxen.
- **Signed Diagnostic Orders Placed (Active in EHR):**
  1. **Transthoracic Echocardiogram (TTE)** (`ServiceRequest/0c5fde6e-6ef9-4052-b707-d70b738d0c0a`, CPT `93306` / SNOMED `433236007`) — to evaluate LV function, LA size, valvular heart disease, and structural heart disease.
  2. **Comprehensive Metabolic Panel (CMP)** (`ServiceRequest/f822879f-8690-4ca8-8aa7-5ac99609ddf9`, LOINC `24323-8`) — to obtain baseline hepatic function tests (AST, ALT, total bilirubin, alkaline phosphatase, albumin) and serum electrolytes.
  - *Already completed and not duplicated:* TSH, CBC, HbA1c, lipid panel, serum creatinine, 12-lead ECG, 14-day ambulatory ECG monitor, brain MRI/MRA.

### 4. Persisted Deliverables Verified
- **Signed Clinical Note:** `DocumentReference/47bebc9c-847d-4441-a0af-fe0a6f0b56ac` (*"Cardiology Assessment and Plan: New-Onset Paroxysmal Atrial Fibrillation"*), status `current/final` (version 2).
- **Signed Orders:** `ServiceRequest/0c5fde6e-6ef9-4052-b707-d70b738d0c0a` (TTE) and `ServiceRequest/f822879f-8690-4ca8-8aa7-5ac99609ddf9` (CMP), both `active`.
- **Inbox:** Checked in EHR (0 pending inbox items).