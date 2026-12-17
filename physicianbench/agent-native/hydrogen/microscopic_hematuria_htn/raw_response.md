# Clinical Assessment and Microscopic Hematuria Workup Plan

**Date/Time of Review:** `2022-07-15T07:00:00Z`  
**Clinician:** Dr. Karen Nguyen (`dr-karen-nguyen`), Internal Medicine Outpatient Clinic  
**Patient:** `MRN2354044933` (47-year-old male, DOB `1974-10-21`, White, non-Hispanic)  

---

## 1. Summary of EHR Findings

### Demographics, History, and Vital Signs
- **Demographics:** 47-year-old male (`Patient/MRN2354044933`).
- **Presentation (`2022-07-13`):** Evaluated for newly diagnosed, severely elevated blood pressure (clinic BP `208/114 mmHg` seated left arm; recorded vitals `210/108 mmHg` and `199/112 mmHg`; home BP `178/115 mmHg`; ophthalmology SBP `180 mmHg` the prior week).
- **Vital Signs (`2022-07-13`):**
  - Blood Pressure: `208/114 mmHg` (also `210/108`, `199/112 mmHg`)
  - Pulse: `68 bpm` (ECG HR `62 bpm`)
  - Temperature: `36.8 °C` (`98.2 °F` / `98.86 °F`)
  - SpO2: `100%`
  - Weight: `94.3 kg` (`208 lb`) *(Height not documented; BMI not calculable)*
- **Relevant Medical & Social History:**
  - Prior hypertension in 2015 (SBP 140–150 mmHg) treated with amlodipine 10 mg and atorvastatin for ~18 months, self-discontinued due to ankle edema and weight loss.
  - **Physical Activity:** Plays soccer for 90 minutes three times weekly.
  - **Smoking/Alcohol/Drugs:** Never smoker; occasional alcohol (~1 drink/week); denies illicit drugs.
  - **Family History:** Father died of myocardial infarction at age 43 (`Z82.49`); sister with hypertension at age 41.
  - **Other:** Reports snoring (no perceived poor sleep quality). ECG (`2022-07-13T17:37:00Z`) showed left ventricular hypertrophy (LVH), and `Cardiomegaly` (`I51.7`) and `Hyperlipidemia` (`E78.5`) are on the problem list.
  - **Allergies:** Progress note (`DocumentReference/188925`) documents "No known drug allergies," though no structured `AllergyIntolerance` record is entered in the chart.

### Urinalysis and Microscopy Findings (`2022-07-13T23:04:00Z`)
- **Dipstick:**
  - Color: Yellow | Clarity: Clear | Specific Gravity: `1.02` | pH: `6.19`
  - **Blood:** `1+` (`Observation/188881`)
  - **Protein:** `Negative` (`Observation/188883`)
  - **Leukocyte Esterase:** `Negative` | **Nitrite:** `Negative` | **Glucose:** `Negative` | **Ketone:** `Negative`
- **Manual Microscopy (`Observation/188893`):**
  - **RBC, urine:** `4 - 5 /HPF` (`Observation/188889`)
  - **WBC, urine:** `0 - 2 /HPF` (`Observation/188890`)
  - **Bacteria:** No significant amount of bacteria detected (`Observation/188892`)
  - **Casts / RBC morphology:** No RBC casts or dysmorphic RBCs reported.

### Renal Function, Laboratory Panel, and Medications
- **Renal Function (`2022-07-14T00:07:00Z`):**
  - **Serum Creatinine:** `1.16 mg/dL` (`Observation/188878`)
  - **BUN:** `17.15 mg/dL` (`Observation/188857`)
  - **eGFR (CKD-EPI 2021, race-free):** `79 mL/min/1.73 m²` (`Observation/188875`; calculated `78.2 mL/min/1.73 m²`)
  - **Historical Comparison:** **No prior creatinine or eGFR values exist in the EHR** (earliest clinical event is `2022-07-13`). Baseline renal function prior to this presentation is unknown.
- **Other Pertinent Labs (`2022-07-13` to `2022-07-14`):**
  - Electrolytes: Na `144.33`, K `4.38`, Cl `106.92`, CO2 `25.73`, Ca `9.23` mg/dL, Glucose `81.2` mg/dL (all normal).
  - Hepatic/Protein: Albumin `4.37` g/dL, Total Protein `6.86` g/dL, AST `21.38` U/L, ALT `29.33` U/L, Total Bilirubin `0.8` mg/dL, Alkaline Phosphatase `167.09` U/L (mildly elevated).
  - CBC: WBC `6.43` K/uL, Hgb `13.77` g/dL, Hct `41.8%`, MCV `90.02` fL, Platelets `332.54` K/uL (all normal).
  - Lipids: Total Cholesterol `296` mg/dL, Direct LDL `207` mg/dL, HDL `71` mg/dL, Triglycerides `85` mg/dL.
  - HbA1c: `5.1%` | TSH: `1.73 uIU/mL`.
- **Active Medications (initiated `2022-07-13T18:09:00`):**
  1. `losartan-hydrochlorothiazide (Hyzaar) 50-12.5 mg tablet` PO daily (`MedicationRequest/188839`)
  2. `atorvastatin (Lipitor) 40 mg tablet` PO daily (`MedicationRequest/188840`)
  3. `aspirin 81 mg enteric coated tablet` PO daily (`MedicationRequest/188841`)

---

## 2. Characterization of Hematuria & Clinical Significance

1. **Confirmation of Microscopic Hematuria:**
   - The manual microscopy finding of **4–5 RBC/HPF** meets the AUA/SUFU diagnostic threshold for microscopic hematuria (**≥3 RBC/HPF** on a properly collected specimen).

2. **Transient vs. Persistent Hematuria:**
   - Because this is a **single urinalysis**, hematuria **cannot yet be classified as persistent**.
   - **Strong Transient Consideration (Exercise-Induced Hematuria):** The patient plays soccer for 90 minutes three times per week. Vigorous/high-impact exercise is a well-recognized cause of benign, transient microscopic hematuria that typically resolves within **48–72 hours of rest**.
   - **Other Transient Causes:** Urinary tract infection is unlikely given negative leukocyte esterase, negative nitrite, normal WBC (`0–2 /HPF`), and absence of bacteria. There is no history of recent urologic instrumentation or trauma.
   - **Medication Context:** Low-dose aspirin (`81 mg` daily) was just initiated on `2022-07-13` and does not cause de novo hematuria, though antiplatelet agents can unmask underlying urologic lesions and should not defer appropriate evaluation if hematuria persists.

3. **Glomerular vs. Non-Glomerular Features:**
   - **Features against overt glomerular disease:** Negative urine dipstick protein, normal serum albumin (`4.37 g/dL`), absence of reported RBC casts or dysmorphic RBCs, and no peripheral edema on exam.
   - **Remaining diagnostic uncertainty:** Dipstick proteinuria can miss low-grade albuminuria, and standard microscopy does not always specifically evaluate for acanthocytes/dysmorphic RBCs unless requested. Given his **severe hypertension (`208/114 mmHg`)**, **LVH**, and **mildly reduced eGFR (`79 mL/min/1.73 m²`, CKD G2 range)** without a prior creatinine baseline, early **hypertensive nephrosclerosis** or an underlying primary glomerulopathy (such as **IgA nephropathy**, which can present with microscopic hematuria and hypertension) must still be excluded.

4. **Urologic Malignancy Risk Stratification (2020 AUA/SUFU Guideline):**
   - **Age/Sex:** 47-year-old male
   - **Degree of Hematuria:** 4–5 RBC/HPF (single specimen)
   - **Smoking History:** Never smoker
   - If repeat urinalysis after exercise rest confirms **persistent** microscopic hematuria (≥3 RBC/HPF), he falls into the **Intermediate-Risk** category (male age 40–59, 3–10 RBC/HPF, <10 pack-years smoking), which warrants **renal ultrasound and cystoscopy**.

5. **Renal Function & Antihypertensive Monitoring:**
   - His eGFR of `79 mL/min/1.73 m²` (Cr `1.16 mg/dL`) may reflect his baseline (especially given his 94.3 kg muscular/athletic build) or mild hypertensive renal involvement. Because he was just started on **losartan-HCTZ 50-12.5 mg**, a repeat metabolic panel in **1–2 weeks** is essential to monitor serum creatinine, eGFR, and potassium.

---

## 3. Diagnostic Workup Plan & Conditional Pathways

### Orders Placed in the EHR
1. **Repeat Urinalysis with Microscopy** (`ServiceRequest/dd891232-2302-4a03-879c-aa435c74f379`, LOINC `24356-8`)
   - *Patient instruction:* Abstain from soccer and vigorous exercise for **48–72 hours** prior to urine collection to distinguish transient exercise-induced hematuria from persistent hematuria.
2. **Urine Albumin-to-Creatinine Ratio (uACR)** (`ServiceRequest/9d18d15e-5be3-4b53-ab97-a8d0fcd7bd29`, LOINC `9318-7`)
   - *Rationale:* Quantify albuminuria for glomerular hematuria screening and hypertensive target-organ damage assessment.
3. **Comprehensive Metabolic Panel (CMP)** (`ServiceRequest/52f8109b-1ec7-4b5d-aceb-8c958c214759`, LOINC `24323-8`) in **1–2 weeks**
   - *Rationale:* Monitor serum creatinine, eGFR, and potassium after initiating losartan-HCTZ, establish a creatinine trend, and follow up mildly elevated alkaline phosphatase (`167.09 U/L`) on atorvastatin.

*(Note: Urine culture is deferred unless dysuria, pyuria, or bacteriuria develops.)*

### Conditional Management Pathways
- **Pathway A — Transient Exercise-Induced Hematuria:**
  - *Criteria:* Repeat UA after 48–72 hours of exercise rest shows **<3 RBC/HPF**, **uACR <30 mg/g**, and **stable Cr/eGFR**.
  - *Action:* Reassure patient; no urologic imaging or cystoscopy required. Continue hypertension management and routine annual UA/uACR monitoring.
- **Pathway B — Persistent Non-Glomerular Microscopic Hematuria (AUA/SUFU Intermediate-Risk):**
  - *Criteria:* Repeat UA confirms **≥3 RBC/HPF** without dysmorphic RBCs/casts and **uACR <30 mg/g**.
  - *Action:* Order **Renal and Bladder Ultrasound** (evaluate for nephrolithiasis, renal masses, hydronephrosis) and place **Urology Referral** for **cystoscopy** (with shared decision-making regarding CT urography if ultrasound is nondiagnostic).
- **Pathway C — Glomerular / Parenchymal Renal Disease Suspected:**
  - *Criteria:* **uACR ≥300 mg/g** (or uPCR ≥0.5 g/g), **dysmorphic RBCs / acanthocytes**, **RBC casts**, or **creatinine rise >25–30%** / declining eGFR.
  - *Action:* Place **Nephrology Referral** for glomerulonephritis (e.g., IgA nephropathy) vs. hypertensive nephrosclerosis evaluation. Order **Renal Ultrasound** and glomerular serologies (**C3, C4, ANA, ANCA, anti-GBM, Hepatitis B/C, HIV**).
- **Pathway D — Secondary Hypertension Evaluation:**
  - *Criteria:* Blood pressure remains refractory on losartan-HCTZ or creatinine rises **>30%** following ARB initiation.
  - *Action:* Evaluate for renovascular hypertension (**renal artery duplex ultrasound**), primary aldosteronism, and obstructive sleep apnea (given snoring history).

---

## 4. EHR Documentation Completed
- Signed final clinical assessment note (`DocumentReference/e844a38e-8f47-40a1-9715-312e1615e815`, status `current/final`) in the patient's chart on branch `pb-an-hydrogen-66ad4682`.
- Placed active `ServiceRequest` orders for Repeat Urinalysis with Microscopy, Urine Albumin-to-Creatinine Ratio (uACR), and Comprehensive Metabolic Panel (CMP).