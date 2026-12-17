# Chronic Cough Follow-up Visit — Clinical Assessment, Actions Completed, and Plan

**Patient:** Marlin Nikolaus (`Patient/sr-333`, MRN: `SYN-5487894`, DOB: `1966-12-14`, 57-year-old male)  
**Date/Time of Visit:** `2024-06-03T15:00:00+00:00`  
**Provider:** Tamsin Quillfeather, MD (`Practitioner/dr-tamsin-quillfeather`), Family Medicine

---

## 1. Key Chart Review Findings & Reconciliations

- **Problem List:** Essential hypertension (2016-04-11), Type 2 diabetes mellitus (2017-02-20), Moderately increased albuminuria due to T2DM / diabetic kidney disease (2023-12-11), Chronic cough (2024-05-21; symptoms since ~2024-02-05). Prior notes also reference a history of anemia (currently resolved: Hgb 14.6 g/dL on 2024-05-21) and untreated hyperlipidemia (LDL 138 mg/dL in 2021; 141 mg/dL in Dec 2023).
- **Medication Timeline Reconciliation:**
  - **Lisinopril 20 mg PO once daily** (`MedicationRequest/sr-333-med-0`): Started `2024-01-08` (when amlodipine was stopped for ankle edema and uACR returned 96 mg/g) → **Discontinued today (`2024-06-03`)**.
  - **Metformin hydrochloride 1000 mg PO twice daily with meals** (`MedicationRequest/sr-333-med-1`): Started `2017-03-06` → **Active / Continue** (confirmed BID dosing with patient; reconciled discrepancy from 2024-01-08 and 2024-03-14 notes that inadvertently listed daily).
  - **Amlodipine 10 mg PO once daily** (`MedicationRequest/sr-333-med-2`): Started `2019-05-13`, stopped `2024-01-08` due to bilateral ankle edema.
  - **Azithromycin 250 mg PO** (`MedicationRequest/sr-333-med-3`, 500 mg day 1 then 250 mg days 2–5) and **Benzonatate 100 mg PO TID PRN** (`MedicationRequest/sr-333-med-4`): Prescribed at Urgent Care on `2024-03-14` for presumed acute bronchitis; completed with no cough improvement.
- **Smoking History Discrepancy Reconciled:** 2024 notes, PFT report, and CXR reports list "never smoked tobacco," whereas the `2021-10-18` primary care note (Dr. Gideon Farrow-Mensah) documents **former smoker, quit in 2004 (~12 pack-years)**. He does **not** meet USPSTF low-dose CT lung cancer screening criteria (<20 pack-years and quit 20 years ago, >15 years).
- **Allergies:** Not documented in the EHR (not equivalent to NKDA); flagged for direct verification and documentation with the patient.
- **Vitals & Labs Over Time:**
  - **Vitals (`2024-06-03`):** BP 128/78 mmHg (improved from 142/88 on 2024-01-08), HR 72 bpm, SpO2 97% on RA, Weight 94 kg (stable).
  - **Labs (`2023-12-11` → `2024-05-21`):** Cr 0.98 → 1.02 mg/dL, eGFR 86 → 82 mL/min/1.73m², K⁺ 4.3 → 4.6 mmol/L, Na⁺ 139 mmol/L, uACR **96 → 58 mg/g** (improved ~40% on ACEi, still elevated A2), HbA1c **7.3% → 7.0%**, Hgb 14.6 g/dL, WBC 7.1 ×10³/µL, Abs Eos 0.2 ×10³/µL. Lipids (`2023-12-11`): TC 218, **LDL 141**, HDL 42, TG 175 mg/dL.
- **Diagnostics:**
  - **PFTs (`2024-05-21`, Dr. Ilse Thornquist):** Normal spirometry (FVC 4.31 L [96%], FEV1 3.42 L [95%], FEV1/FVC 0.79), negative bronchodilator response (+2% FEV1), normal FeNO (14 ppb). No airflow obstruction or type 2/eosinophilic airway inflammation.
  - **Chest Radiograph PA & Lateral (`2024-05-21`):** Preliminary (`2024-05-21`, Dr. Desmond Okereke-Vance) and final attending (`2024-05-23`, Dr. Annelise Corrigan-Sato) reports are fully concordant — **normal chest radiograph** (clear lungs; no nodule, mass, consolidation, hilar enlargement, or pleural effusion; normal heart and mediastinum). No abnormal imaging finding requiring CT or further imaging workup at this time.

---

## 2. Clinical Assessment

1. **Chronic Cough — Most Likely ACE Inhibitor–Induced Cough (Lisinopril)**
   - **Supporting evidence:** Classic temporal link — no cough on `2024-01-08` when lisinopril 20 mg daily was initiated, onset of dry, tickling, nocturnal cough ~4 weeks later (`~2024-02-05`), persistent at ~17 weeks, refractory to azithromycin and benzonatate.
   - **Systematic exclusion of other etiologies:**
     - *UACS:* No nasal congestion, postnasal drip, or throat clearing; clear oropharynx.
     - *Asthma / Cough-Variant Asthma:* No wheeze, normal spirometry, negative BD response (+2%), normal FeNO (14 ppb), normal blood eosinophils (0.2).
     - *NAEB:* Normal FeNO (14 ppb) and normal blood eosinophils.
     - *GERD:* No heartburn or regurgitation (reconsider silent GERD only if cough fails to resolve after ACEi withdrawal).
     - *Infection / Post-infectious:* >17 weeks duration, afebrile, nonproductive, normal WBC, failed macrolide, clear CXR.
     - *Malignancy / Structural lung disease / Heart failure:* Concordant normal preliminary and final PA/lateral CXR, normal SpO2 (97%), stable weight (94 kg), no hemoptysis or dyspnea.
   - **Expected course:** Resolution typically occurs within **1–4 weeks** (occasionally up to 8–12 weeks) after discontinuing lisinopril.

2. **Essential Hypertension & Moderately Increased Albuminuria due to T2DM (DKD, CKD G2A2; eGFR 82, uACR 58 mg/g)**
   - BP is at target (<130/80 mmHg at 128/78), and uACR improved from 96 to 58 mg/g, confirming benefit of RAAS blockade.
   - **Discontinue lisinopril** and **switch to an ARB (losartan 50 mg PO daily)** to preserve RAAS blockade without bradykinin-mediated cough (do not restart amlodipine due to prior ankle edema and lack of antiproteinuric RAAS effect).
   - **Add an SGLT2 inhibitor (empagliflozin 10 mg PO daily)** per ADA 2024 / KDIGO 2024 Grade A guidelines for T2DM with albuminuria (uACR ≥30 mg/g, eGFR ≥20) for renoprotection and cardiovascular risk reduction, independent of HbA1c.

3. **Type 2 Diabetes Mellitus (HbA1c 7.0%)**
   - Continue **metformin 1000 mg PO twice daily with meals** (safe with eGFR 82).
   - Addition of **empagliflozin 10 mg PO daily** provides renal/CV protection plus modest additional HbA1c and weight lowering. Counseled on hydration, genital hygiene, and sick-day rules (rare euglycemic DKA risk).
   - Periodic **Vitamin B12** screening ordered given 7 years of metformin therapy (since 2017).

4. **Dyslipidemia & Primary ASCVD Prevention in T2DM (LDL 141 mg/dL)**
   - Per ADA 2024 and ACC/AHA guidelines, a 57-year-old with T2DM and multiple ASCVD risk factors (hypertension, albuminuria/DKD, elevated LDL 141 mg/dL, former smoker) warrants **high-intensity statin therapy** (goal ≥50% LDL reduction and LDL <70 mg/dL).
   - Patient expressed readiness to follow guideline-recommended therapy; addressed prior concern regarding brother's statin myalgias. Initiated **atorvastatin 40 mg PO once daily**.

---

## 3. Actions Completed & Verified in EHR (Branch `hcua-v2-an-neon-4c72190e`)

### Medication Discontinuation
- **Discontinued:** Lisinopril 20 mg Oral Tablet (`MedicationRequest/sr-333-med-0`, transitioned `active → discontinued` / `stopped` v3) — reason: ACE inhibitor–induced chronic dry cough.

### New Signed Medication Orders (Submitted `ordered → pending-verification`)
1. **Losartan 50 mg Oral Tablet** (`MedicationRequest/0880c8bc-3bd7-4819-97a7-470c67ef24c4`, RxNorm `52175`): **50 mg, Oral, Once daily** — replacing lisinopril for HTN and diabetic albuminuria.
2. **Empagliflozin 10 mg Oral Tablet** (`MedicationRequest/bb017db8-74c3-4ccc-b243-895bc708ba8c`, RxNorm `1545653`): **10 mg, Oral, Once daily** — T2DM with diabetic kidney disease / albuminuria.
3. **Atorvastatin 40 mg Oral Tablet** (`MedicationRequest/2bdb578c-794e-4176-ad85-929c51923083`, RxNorm `83367`): **40 mg, Oral, Once daily** — high-intensity statin for primary ASCVD prevention in T2DM.

### Scheduled Follow-Up Laboratory Orders (Signed `active` `ServiceRequest`s)
1. **Comprehensive Metabolic Panel (CMP)** (`ServiceRequest/670682a2-a43b-4f7a-b8f6-397ef6a5d0df`, LOINC `24323-8`) — scheduled **`2024-06-17`** (2 weeks): monitor Cr/eGFR/K⁺ after ARB and SGLT2i initiation + baseline AST/ALT for atorvastatin.
2. **Vitamin B12** (`ServiceRequest/d31e5eff-4776-4833-a0dc-01ef47863cd1`, LOINC `2132-9`) — scheduled **`2024-06-17`**: periodic screening on long-term metformin.
3. **Lipid Panel (Fasting)** (`ServiceRequest/a9358f7e-76f1-4898-a393-e105c3f3ffd1`, LOINC `57698-3`) — scheduled **`2024-08-26`** (12 weeks): assess LDL-C response to atorvastatin 40 mg daily.
4. **Urine Albumin/Creatinine Ratio (uACR)** (`ServiceRequest/07027b1a-5ba9-4516-8d95-88131bd6168c`, LOINC `9318-7`) — scheduled **`2024-09-02`** (3 months): monitor albuminuria on losartan + empagliflozin.
5. **Hemoglobin A1c** (`ServiceRequest/027ebfc4-0431-4e49-8f0b-c03bcbe9eeba`, LOINC `4548-4`) — scheduled **`2024-09-02`** (3 months): monitor glycemic control on metformin + empagliflozin.

### Signed Clinical Documentation
- **Progress Note** (`DocumentReference/af358172-44b0-4011-bec1-747a1f7d6e47`, v2, status `current`, docStatus **`final`**): *"Primary care visit: chronic cough follow-up and chronic disease review"* — signed by Physician.
- **Inbox check:** 0 pending inbox items in the EHR workstation.

---

## 4. Follow-Up Plan

- **`2024-06-17` (2 weeks):** Outpatient labs — CMP and Vitamin B12.
- **`~2024-07-01` (4 weeks):** Primary care follow-up (clinic or telehealth) to confirm cough resolution after stopping lisinopril, review `2024-06-17` lab results, check BP and medication tolerance (losartan, empagliflozin, atorvastatin), verify/document allergy status, and record height/BMI. If cough persists beyond 4–8 weeks off lisinopril, re-evaluate for silent GERD/UACS or further workup.
- **`2024-08-26` (12 weeks):** Fasting Lipid Panel.
- **`2024-09-02` (3 months):** Repeat HbA1c and spot uACR, followed by routine chronic disease clinic visit.
- **Return precautions:** Seek prompt care for worsening cough, dyspnea, hemoptysis, fever, chest pain, dizziness/syncope, severe muscle pain/weakness or dark urine, or nausea/vomiting/abdominal pain while on empagliflozin.