### Geriatric Cardiology E-Consult Assessment & Management Plan

**Patient:** Noe Klocko (MRN: SYN-0049259; DOB: 1945-07-22; Age: 78 years; Male)  
**Consult Date:** 2024-06-03  
**Consulting Cardiologist:** Dr. Cassius Lindqvist-Obi (`dr-cassius-lindqvist-obi`)

---

### 1. Review of Clinical History & Diagnostic Findings

* **Rhythm Monitoring & Vitals:**
  * **14-day ambulatory patch monitor (2024-05-06 to 2024-05-20):** Persistent atrial fibrillation (100% burden), mean heart rate 92 bpm, minimum 64 bpm, maximum 132 bpm, no pauses > 2.0 seconds.
  * **Recent Clinic Vitals (2024-05-30):** BP 104/66 mmHg, HR 104 bpm (irregularly irregular), Weight 79 kg.
* **Underlying Cardiac History (Outside Records & Laboratory Reports):**
  * **Red-Flag Clinical Features:** Bilateral carpal tunnel syndrome (status post release in 2017), lumbar spinal stenosis, exertional dyspnea, ankle edema, intolerance to antihypertensive therapy (amlodipine discontinued due to hypotension), and markedly elevated NT-proBNP (2,450 pg/mL).
  * **ECG (2023-11-20):** Sinus rhythm with low QRS voltage in the limb leads.
  * **Transthoracic Echocardiogram (2023-11-20):** Preserved LVEF 60%, severe concentric LV wall thickening (16 mm), grade 2 diastolic dysfunction, and classic apical-sparing longitudinal strain pattern.
  * **Tc-99m PYP Scintigraphy (2023-12-04):** Perugini grade 3 myocardial uptake with heart-to-contralateral (H/CL) ratio of 1.9.
  * **Monoclonal Gammopathy Evaluation (2024-01-18):** Serum and urine immunofixation negative for monoclonal protein; normal serum free light chains (kappa 15.2 mg/L, lambda 12.9 mg/L, kappa/lambda ratio 1.18), effectively ruling out AL amyloidosis.
* **Renal Function, Weight & Bleeding History:**
  * **Renal Function (2024-05-30):** Serum creatinine 1.12 mg/dL, eGFR 66 mL/min/1.73m² (estimated Cockcroft-Gault CrCl ~61 mL/min).
  * **Weight:** 79 kg.
  * **Hematology & Bleeding Risk:** Hemoglobin 13.8 g/dL, platelets 214 × 10⁹/L, TSH 2.1 mIU/L. No history of gastrointestinal bleeding, intracranial hemorrhage, or major bleeding.

---

### 2. Clinical Assessment

1. **Underlying Diagnosis: Confirmed Transthyretin (ATTR) Cardiac Amyloidosis**
   * Non-biopsy diagnostic criteria for ATTR cardiac amyloidosis are definitively met (Grade 3 Tc-99m PYP myocardial uptake with negative monoclonal protein evaluation). This underlying infiltrative/restrictive cardiomyopathy fundamentally alters atrial fibrillation management.

2. **Stroke Prevention (Anticoagulation) & Dose Rationale**
   * **Recommendation:** Initiate **Apixaban 5 mg PO twice daily (BID)**.
   * **Indication:** Patients with cardiac amyloidosis and atrial fibrillation have an exceptionally high risk of left atrial thrombus and thromboembolism due to atrial mechanical dysfunction/stasis. Oral anticoagulation is strongly indicated **regardless of CHA₂DS₂-VASc score** (which is also elevated here at 4: Age ≥ 75 [2], Hypertension [1], Heart Failure/Cardiomyopathy [1]).
   * **Aspirin 81 mg daily** (proposed in primary care) is **inadequate and not recommended** for stroke prevention in atrial fibrillation, particularly in ATTR cardiac amyloidosis.
   * **Dosing Rationale:** Standard-dose apixaban is 5 mg BID. Dose reduction to 2.5 mg BID requires ≥ 2 of the following 3 criteria: Age ≥ 80 years, Weight ≤ 60 kg, or Serum Creatinine ≥ 1.5 mg/dL. This patient meets **0 of 3 criteria** (age 78 years, weight 79 kg, Cr 1.12 mg/dL), so full-dose **5 mg PO BID** is indicated.

3. **Rate Control & Agents to Avoid**
   * **Current Rate Control:** Mean HR on 14-day patch was **92 bpm** (within lenient rate-control targets < 110 bpm). Given his restrictive physiology (fixed stroke volume, heart-rate-dependent cardiac output) and borderline low blood pressure (104/66 mmHg), **no rate-control medication is indicated at this time**.
   * **Agents Strictly Avoided / Contraindicated:**
     * **Non-dihydropyridine calcium channel blockers (diltiazem, verapamil):** **CONTRAINDICATED** in cardiac amyloidosis. They bind to amyloid fibrils and can precipitate severe hypotension, negative inotropy, heart block, and acute decompensated heart failure. **Do NOT initiate diltiazem.**
     * **Digoxin:** Avoid (or use only with extreme caution), as it binds to amyloid fibrils and carries a high risk of toxicity even at normal serum concentrations.
     * **Beta-blockers:** Generally poorly tolerated in cardiac amyloidosis due to fixed stroke volume and hypotension; avoid unless strictly necessary at very low doses with close hemodynamic monitoring.
   * **Safe Future Option if Needed:** If rhythm or additional rate control becomes necessary for symptoms, **low-dose amiodarone** is generally the best-tolerated agent in cardiac amyloidosis.

---

### 3. Management Plan & Follow-Up

1. **Anticoagulation:**
   * Start **Apixaban 5 mg PO twice daily** immediately for stroke prevention in AFib with ATTR cardiac amyloidosis.
   * Do **not** start aspirin 81 mg daily.
2. **Rate Control / Existing Medications:**
   * Do **not** start diltiazem.
   * Continue **furosemide 20 mg PO daily** for volume management and monitor daily weights, orthostatic symptoms, and renal function/electrolytes.
3. **Specialty Referral & Disease-Modifying Therapy:**
   * Refer to **Cardiology / Heart Failure / Cardiac Amyloidosis Clinic** to establish local longitudinal care, perform **TTR genetic testing** (to distinguish wild-type ATTRwt from hereditary ATTRv), and evaluate for **disease-modifying ATTR therapy (e.g., tafamidis)**.
4. **Follow-Up:**
   * Primary care follow-up in 2–4 weeks to assess anticoagulation tolerance, bleeding precautions, blood pressure, volume status, and heart rate.

---

### 4. Actions Completed in EHR

* Accessed patient chart (`Patient/sr-292`, MRN `SYN-0049259`) via the EHR interface.
* Reviewed all clinical notes, including the 2024-05-30 PCP progress note, 2024-05-24 14-day ambulatory patch diagnostic report, 2024-01-18 monoclonal gammopathy laboratory report, and 2023-12-11 scanned outside cardiology/amyloidosis records, as well as structured laboratory results.
* Initiated the prescription order workflow for **Apixaban 5 mg PO BID** in the EHR Orders module (note: formulary autocomplete selection, signing of the apixaban order and cardiology/amyloidosis referral order, and filing of the signed e-consult note in the EHR remained pending when the session concluded).