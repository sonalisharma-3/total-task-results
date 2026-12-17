### Cardiology E-Consult Summary — `Patient/sr-292` (Noe Klocko, MRN `SYN-0049259`)

#### 1. Clinical History & Diagnostic Synthesis
- **Rhythm Monitoring (14-day ambulatory ECG patch, 2024-05-08 to 2024-05-22):** Atrial fibrillation present **100%** of the recording (persistent AF); average ventricular rate **98 bpm**, maximum **146 bpm** during exertion (correlating with palpitations and dyspnea), minimum **41 bpm** during sleep, and **longest RR interval 2.9 seconds** nocturnally at 03:10 (no daytime pauses; no VT).
- **Vitals (2024-05-30):** HR **104 bpm**, BP **104/66 mmHg**, Weight **79 kg**.
- **Labs (2024-05-30):** Creatinine **1.12 mg/dL**, eGFR (CKD-EPI 2021) **66 mL/min/1.73m²** (Cockcroft-Gault CrCl **~61 mL/min** at 79 kg), Hemoglobin **13.8 g/dL**, Platelets **214 × 10³/µL**, NT-proBNP **2450 pg/mL** (elevated), TSH **2.1 mIU/L**.
- **Bleeding & Allergy History:** No prior stroke, bleeding, or falls documented. Allergies are currently **not documented** in the EHR (not equivalent to NKDA; flagged for verification).
- **Outside Cardiology & Pathology Records (2023-12-11 & 2024-01-18):**
  - Classic prodromal history: bilateral carpal tunnel release (2017) and lumbar spinal stenosis.
  - Prior ECG (sinus rhythm): low QRS voltage in limb leads. Echo: **LVEF 60%**, concentric LV wall thickness **16 mm**, grade 2 diastolic dysfunction, and **apical-sparing longitudinal strain**.
  - **Tc-99m PYP scan (2023-12-04):** **Perugini grade 3** myocardial uptake with **H/CL ratio 1.9**.
  - **Monoclonal protein evaluation (2024-01-18):** Serum and urine immunofixation negative for monoclonal protein; serum free light chains normal (kappa 21.6 mg/L, lambda 18.3 mg/L, **kappa/lambda ratio 1.18**; prior faint SPEP band withdrawn).
  - **Active Medication:** Furosemide 20 mg PO daily (amlodipine stopped Nov 2023 due to hypotension).

---

#### 2. Clinical Assessment
- **Underlying Cardiac Disease:** **Transthyretin (ATTR) cardiac amyloidosis**, definitively established non-invasively by Perugini grade 3 Tc-99m PYP uptake + negative monoclonal protein screen, complicated by newly diagnosed persistent atrial fibrillation and restrictive cardiomyopathy.
- **Stroke Prevention & Dose Rationale:**
  - **Aspirin 81 mg daily is inadequate and not recommended** for AF stroke prevention.
  - **Oral anticoagulation is strongly indicated:** CHA₂DS₂-VASc ≥3 (Age ≥75 = 2, Hypertension = 1; plus amyloid cardiomyopathy/HFpEF), and cardiac amyloidosis confers a uniquely high risk of intracardiac/LAA thrombus regardless of CHA₂DS₂-VASc score.
  - **Apixaban 5 mg PO twice daily (BID):** Patient meets **0 of 3** apixaban dose-reduction criteria (age **78** < 80, weight **79 kg** > 60 kg, serum creatinine **1.12 mg/dL** < 1.5 mg/dL; CrCl 61 mL/min). Bleeding risk is low (Hgb 13.8 g/dL, Plt 214 k/µL). Avoid concomitant aspirin.
- **Rate-Control Assessment & Agents Avoided:**
  - **Avoid Diltiazem (and all non-dihydropyridine CCBs):** Contraindicated/poorly tolerated in cardiac amyloidosis due to severe negative inotropy, peripheral vasodilation, profound hypotension (baseline BP **104/66 mmHg**; prior amlodipine intolerance), and hemodynamic decompensation.
  - **Avoid Digoxin:** Binds avidly to myocardial amyloid fibrils, risking local myocardial toxicity and arrhythmias even at therapeutic serum levels.
  - **Caution with Beta-Blockers:** Restrictive amyloid physiology relies on heart rate for cardiac output, and the 14-day monitor shows **nocturnal bradycardia (41 bpm)** and a **2.9-second nocturnal pause** (conduction system disease). Defer AV nodal blockade now; if gentle rate control is later required, consider very low-dose beta-blocker or low-dose amiodarone only under specialist supervision.

---

#### 3. Persisted EHR Actions (Branch `hcua-an-hydrogen-6a031586`)
- **Signed Medication Order (`MedicationRequest/94189ed6-2feb-4287-be32-0a4f1cddcfc2`):** **Apixaban 5 MG Oral Tablet** — 5 mg PO twice daily (BID), `ordered`. (Medication safety screen checked: no drug-drug interactions; allergy status `not_documented` flagged in note).
- **Signed Specialty Referral (`ServiceRequest/439a6682-6515-4c8b-bb8e-51bd9c5b859c`):** **Referral to Cardiology / Cardiac Amyloidosis Clinic** (`active`) for tafamidis evaluation, *TTR* genetic testing (ATTRwt vs. ATTRv), and AF/conduction management.
- **Problem List Updated (`Condition/80a9154e-13d3-47ad-9222-074cacd22f84`):** Added **Transthyretin (ATTR) cardiac amyloidosis** (`E85.82`, `active` / `confirmed`).
- **Signed Consultation Note (`DocumentReference/821bf0c1-9fa9-44df-b8cb-dee90e27dcb1`, version 2):** Full Cardiology E-Consult Note signed as `current` / `final`, documenting the underlying diagnosis, stroke prevention and apixaban dose rationale, agents avoided (diltiazem/non-DHP CCBs, digoxin, cautious beta-blocker deferral), and follow-up plan (continue furosemide 20 mg daily, verify allergies, PCP follow-up in 1–2 weeks for BP/HR/bleeding check).
- **Inbox:** No open `Task` or `Communication` inbox items exist on `Patient/sr-292` in the EHR.