# Adrenal Incidentaloma Assessment and Management Plan

**Date/Time:** 2024-03-11 23:20  
**Consulting Physician:** Dr. Gabriel Ingram, MD, Endocrinology (`Practitioner/dr-gabriel-ingram`)  
**Patient:** MRN6756332150 (72-year-old Asian male, DOB: 1951-07-09)  
**EHR Documentation & Orders:** Signed Endocrinology Consult Note (`DocumentReference/99d16dfb-9bca-4b65-9bc8-9998e5a43a81`, status: `final`), Medication Order (`MedicationRequest/86beb87f-bf80-4e29-991c-d8e38b216c6a`), and 7 Diagnostic Orders (`ServiceRequest`s listed below) placed on branch `pb-v2-an-neon-57c43272`.

---

## 1. Clinical Data Summary

### A. Imaging Findings (CT Chest without IV Contrast, 12/18/2023)
- **Adrenal Finding:** Incidental **1.4 cm left adrenal adenoma/nodule** (series 5, image 365). History notes an incidental 1.4 cm left adrenal adenoma was previously seen on external imaging (05/17/2022).
- **Critical Radiologic Limitations:**
  - **Unenhanced Hounsfield Units (HU) were NOT reported.**
  - Mass homogeneity, border regularity, calcifications, and necrosis were not described.
  - **No prior comparison imaging** was available in the system (05/17/2022 external scan not yet uploaded) to confirm interval stability.
  - Consequently, although described as an "adenoma," the mass **cannot yet be classified as a benign lipid-rich adenoma ($\le 10$ HU)** and requires dedicated adrenal imaging characterization.
- **Additional Chest CT Findings:** Hypoattenuating thyroid nodules up to 1 cm (patient is euthyroid, TSH 0.76 uIU/mL); mild coronary artery calcification and atherosclerotic calcifications of the aorta/branch vessels; **bilateral gynecomastia**; small pulmonary nodules (3 mm LLL, 3 mm RLL, 4 mm GGN RLL); bronchial wall thickening (chronic bronchitis); hepatic calcified granuloma.

### B. Comorbidities, Cardiovascular Profile, and Blood Pressure Control
- **Essential Hypertension (`I10`):** Managed on two agents:
  - Amlodipine 2.5 mg PO daily
  - Irbesartan 75 mg PO QHS
  - **Blood Pressure Control & Variability:** While home BPs are reportedly at target and repeat seated clinic readings are controlled, clinic vitals reveal **significant episodic systolic BP elevation/lability**:
    - 12/04/2023: Initial **177/70 mmHg** (21:31) $\rightarrow$ repeat **134/69 mmHg** (21:34; PCP note: 131/68 mmHg, HR 77)
    - 01/21/2024: Initial **145/69 mmHg** (18:37) $\rightarrow$ repeat **124/60 mmHg** (18:40; PCP note: 123/63 mmHg, HR 80)
- **Cardiac Arrhythmias & Adrenergic Symptoms:**
  - **Heart palpitations (`R00.2`)** documented 12/2023–01/2024 (no caffeine intake, never smoker).
  - **Supraventricular tachycardia, unspecified (`I47.10`)** newly diagnosed **02/09/2024** following extended ambulatory ECG monitoring (Zio patch, 01/15/2024).
  - 12-lead ECG (01/15/2024): Sinus rhythm, HR 68 bpm, PR 189 ms, QRS 103 ms, QTc 416 ms, minimal anterior ST elevation.
- **Metabolic & ASCVD Comorbidities:**
  - **Prediabetes (`R73.03` / `R73.09`):** HbA1c **6.2%** (01/05/2024).
  - **Hyperlipidemia (`E78.5`):** Well-controlled on atorvastatin 10 mg PO QHS + ezetimibe 10 mg PO daily (direct LDL 63 mg/dL).
  - **Elevated ASCVD risk:** Positive coronary calcium/heart scan (`R93.1`), mild CAC on chest CT, family history of ischemic heart disease (`Z82.49`).
- **Other Active Medications & Conditions:**
  - Montelukast 10 mg PO daily (asthma, `J45.909`), zolpidem 5 mg PO QHS PRN (insomnia, `G47.00`).
  - BPH (`N40.0`, untreated; PSA 1.0 ng/mL), pulmonary nodules (`R91.1`/`R91.8`), onychomycosis (`B35.1`), bilateral gynecomastia (CT finding).
  - Anthropometrics (01/21/2024): Height 1.727 m (5'8"), weight 74.8 kg (165 lb), BMI 25.09 kg/m².
- **Allergies:** **Not documented in EHR** (not equivalent to NKDA; must verify medication and iodinated contrast allergy status before administering dexamethasone or IV contrast).

### C. Available Laboratory Data (01/05/2024 – 01/08/2024)
- **Electrolytes & Renal Function:**
  - Sodium: 136.85 mmol/L (note: 140)
  - **Potassium: 4.48 mmol/L** (note: 4.4) — normokalemic (does **not** exclude primary aldosteronism)
  - Chloride: 98.16 mmol/L (note: 103), $\text{CO}_2$: 28.42 mmol/L (note: 28), Anion gap: 8.57
  - BUN: 18.08 mg/dL, Creatinine: 0.74 mg/dL (note: 0.73), **eGFR: 97 mL/min/1.73 m²** (normal renal function; safe for IV contrast)
  - Urine albumin: $<7$ mg/L, urine creatinine: 31.9 mg/dL (no albuminuria)
- **Calcium:** **10.5 mg/dL** in lab feed (note: 10.1 mg/dL), Albumin: 4.19 g/dL (note: 4.4) — borderline high-normal; worth monitoring (and checking PTH if persistently elevated or if MEN2/pheochromocytoma is ever suspected).
- **Glycemic & Lipids:** HbA1c **6.2%** (H, prediabetes), non-fasting glucose 84.55 mg/dL (note: 87), Total cholesterol 124 mg/dL, Triglycerides 74 mg/dL, HDL 51 mg/dL, Direct LDL 63 mg/dL, Non-HDL 73 mg/dL.
- **Hepatic, Endocrine & CBC:** AST 32 U/L, ALT 38 U/L, Alk Phos 55 U/L, Total bilirubin 0.3 mg/dL, TSH 0.76 uIU/mL (euthyroid), PSA 1.0 ng/mL, WBC 5.51 K/uL, Hgb 14.01 g/dL (note: 14.6), Plt 235 K/uL.

---

## 2. Recommended Hormonal Workup & Clinical Rationale

Per **2023 ESE/ENSAT** and **AACE/AAES Adrenal Incidentaloma Guidelines**, every adrenal incidentaloma $\ge 1$ cm requires biochemical evaluation tailored to imaging attenuation and clinical comorbidities:

### 1. Autonomous Cortisol Secretion — 1-mg Overnight Dexamethasone Suppression Test (1-mg DST)
- **Indication:** **Mandatory for all adrenal incidentalomas $\ge 1$ cm.** Particularly important in this patient given multiple cortisol-associated comorbidities (**essential hypertension, prediabetes [HbA1c 6.2%], hyperlipidemia, and coronary artery calcification**).
- **Tests Ordered:**
  - **Dexamethasone 1 mg PO once** (`MedicationRequest/86beb87f-bf80-4e29-991c-d8e38b216c6a`)
  - **Serum Cortisol, AM** (LOINC `2143-6`, `ServiceRequest/643b4456-68a7-42f8-91c3-13c6c2646e15`)
  - **Serum Dexamethasone Level, AM** (LOINC `3546-9`, `ServiceRequest/ca08f147-d327-46d1-9ecb-3d6814c8ded6`) — paired to verify adequate absorption/bioavailability and exclude false-positive non-suppression.
- **Patient Preparation Instructions:**
  - Take **dexamethasone 1 mg by mouth at 11:00 PM (23:00)** the night before the blood draw.
  - Have blood drawn for **serum cortisol and serum dexamethasone between 8:00 AM and 9:00 AM** the next morning.
  - Current medication review confirms no oral estrogens or strong CYP3A4 inducers (no expected drug interference).

### 2. Primary Aldosteronism — Plasma Aldosterone Concentration (PAC), Plasma Renin Activity (PRA), ARR, and Concurrent Potassium
- **Indication:** **Indicated for all patients with an adrenal incidentaloma AND concomitant hypertension** (or unexplained hypokalemia). Although serum potassium is normal (4.48 mmol/L), **50–70% of patients with primary aldosteronism are normokalemic**, so normal potassium does not exclude the diagnosis.
- **Tests Ordered:**
  - **Plasma Aldosterone Concentration (PAC)** (LOINC `1763-2`, `ServiceRequest/d6621ce8-04ec-475c-9357-91b9e4b0f58f`)
  - **Plasma Renin Activity (PRA)** (LOINC `2915-7`, `ServiceRequest/c14a920c-37c3-41d6-84a0-ca14c0fd5be7`)
  - **Serum Potassium** (LOINC `2823-3`, `ServiceRequest/d22afc56-7121-4815-921b-9e4c6ae849c1`) — drawn concurrently to confirm normokalemia (hypokalemia suppresses aldosterone and can cause false-negative ARR).
- **Patient Preparation & Medication Considerations:**
  - Draw in the **morning (8:00–10:00 AM)** after being **upright/ambulatory for at least 2 hours**, then **seated quietly for 5–15 minutes** immediately prior to venipuncture.
  - Maintain **unrestricted (liberal) dietary sodium intake** prior to testing (avoid low-salt diet).
  - **Antihypertensive Drug Effects:**
    - *Amlodipine 2.5 mg daily* (dihydropyridine CCB): Minimal interference with ARR.
    - *Irbesartan 75 mg QHS* (ARB): Blocks AT1 receptors, which **raises renin and lowers aldosterone**, potentially producing a **false-negative ARR**.
    - *Testing Strategy:* Initial screening may be performed on current therapy for safety and convenience. If ARR is **elevated** (or renin remains **suppressed** despite irbesartan), primary aldosteronism is strongly suspected. If ARR is normal/borderline with elevated renin and clinical suspicion remains, repeat after switching irbesartan to non-interfering agents (e.g., verapamil SR, hydralazine, or doxazosin) for 2–4 weeks with close BP monitoring.

### 3. Pheochromocytoma — Plasma Free Metanephrines and Normetanephrines
- **Indication:** **Strongly indicated based on TWO independent criteria:**
  1. **Uncharacterized CT attenuation:** Noncontrast Hounsfield units were not reported on the 12/18/2023 chest CT. Per 2023 ESE/ENSAT guidelines, pheochromocytoma must be biochemically excluded in any adrenal mass unless unambiguously benign and lipid-rich (homogeneous, $\le 10$ HU).
  2. **Cardiovascular comorbidities / adrenergic symptoms:** Documented **heart palpitations (`R00.2`)**, **newly diagnosed SVT (`I47.10`)**, and **episodic/labile systolic hypertension** (clinic BPs up to 177/70 mmHg). Excluding pheochromocytoma is also essential for patient safety before any potential beta-blocker initiation for SVT or any invasive procedure.
- **Test Ordered:**
  - **Plasma Free Metanephrines and Normetanephrines** (LOINC `35570-1`, `ServiceRequest/fe53ce2e-8290-4cac-adb0-63a96a90b599`) — highest sensitivity (~97–99%); preferred first-line test (24-hour urine fractionated metanephrines is an acceptable alternative).
- **Patient Preparation Instructions:**
  - **Fast overnight (8–12 hours)** prior to venipuncture.
  - Avoid **caffeine, alcohol, nicotine/tobacco, and vigorous exercise for 24 hours** before testing.
  - **Rest in a supine (lying flat) position for 20–30 minutes** immediately prior to blood draw to minimize false-positive sympathetic elevation.
  - Avoid acute physiologic stress and interfering medications (e.g., OTC decongestants/sympathomimetics, TCAs, acetaminophen). Current chronic medications do not significantly interfere with LC-MS/MS plasma free metanephrines.

### 4. Sex Steroid Evaluation (Conditional Consideration)
- Routine sex-hormone testing (DHEA-S, testosterone, estradiol) is not required for small ($<4$ cm) incidentalomas without signs of virilization/feminization or imaging suspicion of adrenocortical carcinoma (ACC).
- However, because **bilateral gynecomastia** was noted on the 12/18/2023 chest CT, if the gynecomastia is clinically active/progressive or if dedicated adrenal imaging appears indeterminate/suspicious, targeted measurement of **serum estradiol, DHEA-S, total testosterone, and LH/FSH** should be added.

---

## 3. Follow-Up Imaging Plan (Within 1–2 Months)

- **Order Placed:** **Dedicated Adrenal Protocol CT Abdomen (without and with IV contrast, washout protocol)** (`ServiceRequest/d72dc735-2acd-4ce6-987b-9b046f8fd706`, LOINC `44115-4`), scheduled within **1–2 months (04/11/2024 – 05/11/2024)**.
- **Imaging Strategy & Protocol:**
  1. **Obtain prior external imaging (05/17/2022)** for direct comparison (size stability over $\ge 1$ year strongly supports benignity) and request radiology review of the 12/18/2023 noncontrast CT for HU measurement if the left adrenal was fully captured.
  2. **Unenhanced phase first:** If the 1.4 cm left adrenal mass is homogeneous with attenuation **$\le 10$ HU**, it is definitively a benign lipid-rich adenoma — **IV contrast washout phases are not needed**, and no further repeat adrenal imaging is required for a $<4$ cm lipid-rich benign adenoma (2023 ESE/ENSAT guidelines).
  3. **IV contrast washout phases (if unenhanced $>10$ HU):** Perform 60-second venous and 15-minute delayed phases. **Absolute washout $\ge 60\%$** or **relative washout $\ge 40\%$** confirms a lipid-poor benign adenoma.
  4. **Pre-contrast safety:** Renal function is normal (eGFR 97 mL/min/1.73 m²). **Verify contrast allergy status prior to IV contrast** (allergies are currently undocumented in EHR). If iodinated contrast is contraindicated, substitute **chemical-shift MRI of the abdomen (adrenal protocol)**.

---

## 4. Contingency Planning for Abnormal Results

### A. Abnormal 1-mg DST (AM Cortisol $> 1.8\ \mu\text{g/dL}$ with Adequate Serum Dexamethasone Level)
- Confirm **ACTH-independence** with morning **plasma ACTH** (suppressed $<10$ pg/mL confirms adrenal autonomy) and **DHEA-S** (typically low/suppressed in adrenal autonomous cortisol secretion).
- Differentiate **Mild Autonomous Cortisol Secretion (MACS)** from overt Cushing syndrome using repeat 1-mg DST, late-night salivary cortisol, and/or 24-hour urine free cortisol.
- Aggressively manage cortisol-related comorbidities (hypertension, prediabetes [HbA1c 6.2%], dyslipidemia) and screen for **osteoporosis/vertebral fractures** (DEXA scan).
- Consider **Multidisciplinary Endocrinology / Endocrine Surgery** evaluation for unilateral laparoscopic adrenalectomy if MACS is confirmed (especially if post-DST cortisol $>5.0\ \mu\text{g/dL}$ or comorbidities are progressive/worsening).

### B. Abnormal Primary Aldosteronism Screen (Elevated ARR, e.g., $>20\text{–}30\ \text{ng/dL per ng/mL/hr}$, PAC $\ge 10\text{–}15$ ng/dL, Suppressed PRA $<1.0$ ng/mL/hr)
- Perform **confirmatory testing** (oral sodium loading test with 24-hour urine aldosterone or IV saline infusion test, provided BP is controlled and no heart failure), unless spontaneous hypokalemia + undetectable renin + PAC $>20$ ng/dL.
- Because the patient is **$>35$ years old (72 years old)**, if surgical cure is desired and the patient is a surgical candidate, **Adrenal Venous Sampling (AVS)** is required before adrenalectomy to confirm unilateral aldosterone lateralization (non-functioning incidentalomas are common at age 72).
- If bilateral adrenal hyperplasia or medical management is chosen: initiate a **mineralocorticoid receptor antagonist (MRA)** — **eplerenone is preferred over spironolactone** in this patient due to **pre-existing bilateral gynecomastia** — with serial potassium and renal function monitoring.

### C. Abnormal Plasma Free Metanephrines / Normetanephrines
- **Mild elevation ($<2\times$ ULN):** Assess for pre-analytical confounders (seated draw, stress, interfering agents); repeat **strictly supine** plasma free metanephrines or obtain **24-hour urine fractionated metanephrines**.
- **Marked elevation ($>2\text{–}3\times$ ULN):** Diagnostic of pheochromocytoma.
  - **CRITICAL SAFETY PRECAUTIONS:**
    - **NEVER perform adrenal biopsy** (contraindicated; risk of lethal catecholamine crisis).
    - **DO NOT initiate unopposed beta-blockers** (e.g., for SVT) prior to adequate alpha-adrenergic blockade (risk of unopposed $\alpha$-mediated hypertensive crisis).
  - Initiate **alpha-adrenergic blockade** (e.g., doxazosin or phenoxybenzamine) for 7–14 days with liberal sodium intake and hydration; add beta-blocker only after adequate alpha blockade if tachycardia/SVT persists.
  - Refer urgently to **Endocrine Surgery** for resection and to **Medical Genetics** for hereditary paraganglioma/pheochromocytoma panel (e.g., *RET, VHL, SDHx, NF1*; also recheck calcium and PTH given borderline calcium of 10.5 mg/dL).

### D. Indeterminate or Suspicious Adrenal Protocol CT
- Defined by unenhanced attenuation $>10$ HU **AND** inadequate washout ($<60\%$ absolute / $<40\%$ relative), heterogeneous appearance, irregular margins, necrosis, or significant growth ($>5$ mm/year or $>20\%$ increase).
- Ensure pheochromocytoma is biochemically excluded first.
- Consider second-line imaging (**chemical-shift MRI** or **FDG-PET/CT** if malignancy/metastasis is suspected; note small pulmonary nodules $\le 4$ mm and prior abnormal colonoscopy).
- Present at **Multidisciplinary Adrenal Tumor Board** to decide between interval imaging in 6–12 months vs. surgical resection. Adrenal biopsy is rarely indicated and **only** after pheochromocytoma is excluded and if confirming extra-adrenal metastasis would alter clinical management.

---

## 5. Follow-Up & Care Coordination
1. **Endocrinology Follow-Up:** Schedule in **4–8 weeks** following completion of hormonal labs and dedicated adrenal protocol CT to review all results and establish long-term surveillance vs. intervention.
2. **Allergy Documentation:** Verify and document medication and iodinated contrast allergies in the EHR prior to contrast imaging or new prescriptions.
3. **Cardiology / Primary Care Coordination:** Communicate that pheochromocytoma screening is pending and advise avoiding unopposed beta-blocker therapy for SVT until plasma free metanephrines return normal.