# ENDOCRINOLOGY CONSULTATION & MANAGEMENT PLAN: ADRENAL INCIDENTALOMA EVALUATION

- **Date / Time of Evaluation:** 2024-03-11 23:20
- **Patient:** MRN6756332150 (DOB: 1951-07-09; Age: 72 years; Sex: Male)
- **Consulting Endocrinologist:** Gabriel Ingram, MD (`Practitioner/dr-gabriel-ingram`)
- **Reason for Consultation:** Endocrinology E-Consult (`Procedure/2347`, 2024-03-11) for evaluation and diagnostic management of an incidental 1.4 cm left adrenal mass identified on chest CT (and external imaging logged 2024-03-02, `Procedure/2348`).
- **EHR Documentation & Orders Status:** Final signed Endocrinology Consult Note (`DocumentReference/7ca94d8b-f9de-4e20-a6e4-ebbef2fc7a3b`), 10 diagnostic laboratory orders, 1 single-dose dexamethasone 1 mg prescription, and 1 dedicated adrenal-protocol CT order placed on branch `pb-an-carbon-75057122`.

---

## 1. Clinical Data Review

### A. Imaging Findings Documenting the Adrenal Mass & Associated Features
- **CT Chest Without IV Contrast (2023-12-18; documented in 2024-01-21 Progress Note `DocumentReference/2508`; follow-up external imaging logged 2024-03-02 `Procedure/2348`):**
  - **Adrenal Finding:** Left adrenal mass described as a **1.4 cm left adrenal adenoma** visualized in the upper abdomen (series/image `5:365`). Clinical history indicates a 1.4 cm incidental left adrenal lesion was previously noted on external chest CT on **2022-05-17**, suggesting apparent dimensional stability (~1.4 cm over ~19 months), although prior outside DICOM images were unavailable for direct radiologic comparison.
  - **Key Radiologic Characterization Gap:** Despite being labeled an "adenoma" on a non-dedicated chest CT, **no unenhanced CT attenuation value in Hounsfield Units (HU), internal homogeneity/border description, or contrast washout kinetics were reported**. Under current ESE/ENSAT (2023) and AACE/AAES guidelines, an adrenal mass cannot be definitively classified as a benign lipid-rich cortical adenoma without documented unenhanced attenuation **$\le 10\text{ HU}$** (or validated contrast washout / chemical-shift MRI criteria).
  - **Additional Clinically Relevant CT Findings:**
    - **Bilateral gynecomastia:** Important physical/radiologic clue in a male with an adrenal mass, prompting evaluation of the sex-steroid (estrogen/androgen) axis alongside medication review.
    - **Thyroid:** Hypoattenuating thyroid nodules up to 1.0 cm.
    - **Cardiovascular:** Mild coronary artery calcification and atherosclerotic calcifications of the aorta and branch vessels.
    - **Pulmonary:** Multiple small pulmonary nodules $\le 4\text{ mm}$ (3 mm solid left lower lobe `4:158`, 3 mm solid right lower lobe `4:176`, 4 mm ground-glass nodule vs. vascular confluence posterior basal right lower lobe `4:261`), mild apical scarring/trace emphysema, scattered calcified granulomas, and moderate diffuse bronchial wall thickening (repeat chest CT planned by PCP for December 2024).
    - **Hepatic:** Calcified hepatic granuloma.

### B. Current Diagnoses & Cardiovascular / Metabolic Comorbidities
- **Adrenal Diagnoses:** Adenoma of left adrenal gland (`D35.02`), Adrenal nodule (`E27.9`), Other specified disorders of adrenal gland (`E27.8`).
- **Cardiovascular Comorbidities (High Impact on Pre-Test Probability of Hormonal Excess):**
  1. **Essential Hypertension (`I10`):** Actively treated on two antihypertensive classes.
  2. **Heart Palpitations (`R00.2`) & Supraventricular Tachycardia (`I47.10`):** Patient reported increasingly noticeable palpitations at his 2023-12-04 visit (attributed at the time to caregiver stress; denies caffeine intake), underwent 12-lead ECG and extended ambulatory Zio patch monitoring on 2024-01-15, and had **Supraventricular tachycardia, unspecified (`I47.10`)** added to his active problem list on **2024-02-09**. Episodic palpitations and documented SVT in a patient with an uncharacterized adrenal mass significantly elevate concern for **pheochromocytoma (catecholamine excess)**, as well as arrhythmogenic remodeling from **primary aldosteronism** or **cortisol excess**.
  3. **Coronary Atherosclerosis & Elevated ASCVD Risk:** Positive/abnormal cardiac CT calcium scan (`R93.1`), mild coronary artery calcification on chest CT, hyperlipidemia (`E78.5`), and family history of ischemic heart disease (`Z82.49`).
  4. **12-Lead ECG (2024-01-15):** Sinus rhythm, HR 68 bpm, PR 189 ms, QRS 103 ms, QT 389 ms, QTc 416 ms, QRS axis 46°, minimal anterior ST elevation.
- **Metabolic & Other Medical Conditions:**
  - **Prediabetes / Abnormal Glucose (`R73.03`, `R73.09`):** HbA1c **6.2%** (2024-01-05)—key cardiometabolic comorbidity associated with **Mild Autonomous Cortisol Secretion (MACS)**.
  - **Other Conditions:** Asthma (`J45.909`), Benign prostatic hyperplasia without LUTS (`N40.0`), Insomnia (`G47.00`), Onychomycosis (`B35.1`), history of abnormal colonoscopy on 2022-10-14 (pathology report to be obtained from prior institution). Never-smoker (`Observation/2346`).
  - **Allergy Status:** **Not documented** in EHR (must be verified prior to contrast-enhanced CT; not equivalent to NKDA).

### C. Current Medications & Blood Pressure Control Assessment
- **Active Medications:**
  1. **Irbesartan (Avapro) 75 mg PO nightly** (Angiotensin II Receptor Blocker [ARB])
  2. **Amlodipine 2.5 mg PO daily** (Dihydropyridine Calcium Channel Blocker [CCB])
  3. **Atorvastatin (Lipitor) 10 mg PO nightly** (Statin)
  4. **Ezetimibe (Zetia) 10 mg PO daily** (Cholesterol absorption inhibitor)
  5. **Montelukast (Singulair) 10 mg PO daily** (Leukotriene receptor antagonist)
  6. **Zolpidem (Ambien) 5 mg PO QHS PRN** (Non-benzodiazepine hypnotic; reduced from 10 mg reported at initial intake)
- **Blood Pressure Trajectory & Control:**
  - **2023-12-04:** Initial automated/triage reading **177/70 mmHg** (`21:31`, `Observation/2446`) $\rightarrow$ repeat **134/69 mmHg** (`21:34`, `Observation/2445`; clinic note text also recorded **131/68 mmHg**, HR 77 bpm).
  - **2024-01-21:** Initial reading **145/69 mmHg** (`18:37`, `Observation/2444`) $\rightarrow$ repeat **124/60 mmHg** (`18:40`, `Observation/2443`; clinic note text recorded **123/63 mmHg**, HR 80 bpm, Weight 74.8 kg, Height 1.727 m, BMI 25.09 kg/m²).
  - **Clinical Assessment:** Although repeat seated clinic readings (124/60–134/69 mmHg) and patient-reported home blood pressures are near target on low-dose dual antihypertensive therapy, **initial clinic systolic blood pressures have spiked up to 177/70 mmHg and 145/69 mmHg**. Taken together with recurrent palpitations and newly diagnosed SVT, this systolic lability mandates ruling out **paroxysmal catecholamine excess (pheochromocytoma)** as well as **primary aldosteronism** and **MACS**.

### D. Available Laboratory Data Review (Collected 2024-01-05 to 2024-01-08; Non-Fasting)
| Category | Analyte | Result (Structured FHIR) | Reference / Flag | Clinical Interpretation for Adrenal Workup |
| :--- | :--- | :--- | :--- | :--- |
| **Electrolytes** | Sodium | **136.85 mmol/L** | 136–145 mmol/L | Normal (low-normal range) |
| | Potassium | **4.48 mmol/L** | 3.5–5.1 mmol/L | Normal; **does NOT exclude primary aldosteronism** (>60–70% of PA patients are normokalemic, and irbesartan raises K+) |
| | Chloride | **98.16 mmol/L** | 98–107 mmol/L | Normal |
| | CO2 (Bicarbonate) | **28.42 mmol/L** | 22–29 mmol/L | Upper-normal; mild metabolic alkalosis tendency can accompany mineralocorticoid/cortisol excess |
| | Anion Gap | **8.57 mmol/L** | Normal | Normal |
| **Renal / Urine** | Creatinine / BUN | **0.74 mg/dL** / **18.08 mg/dL** | Cr 0.6–1.3 mg/dL | Normal renal function |
| | eGFR (CKD-EPI 2021) | **97 mL/min/1.73 m²** | $\ge 60$ | Excellent renal function; safe for iodinated IV contrast |
| | Random Urine Alb/Cr | Alb **<7**; Urine Cr **31.9 mg/dL** | Ratio not calculable | No overt albuminuria |
| **Calcium / Liver** | Serum Calcium | **10.5 mg/dL** | **8.6–10.3 mg/dL (HIGH)** | Mildly elevated in structured lab feed (albumin 4.19 g/dL $\rightarrow$ corrected Ca ~10.35 mg/dL; note text cited 10.1); requires repeat Ca + intact PTH |
| | Albumin / Total Protein | **4.19 g/dL** / **7.1 g/dL** | Alb 3.5–5.2 g/dL | Normal nutritional/synthetic status |
| | AST / ALT / Alk Phos / Tbili | **32.02** / **37.87** / **54.57 U/L** / **0.3 mg/dL** | All within normal limits | Normal hepatic function |
| **Glycemic / Endo** | Hemoglobin A1c | **6.2 %** | **4.0–5.6 % (HIGH)** | **Prediabetes**—supports screening for MACS |
| | Glucose (Non-fasting) | **84.55 mg/dL** | Fasting: No | Normal random glucose; repeat fasting glucose needed |
| | TSH | **0.76 uIU/mL** | 0.4–4.0 uIU/mL | Euthyroid (excludes hyperthyroidism as driver of SVT/palpitations) |
| | PSA | **1.0 ng/mL** | Normal | Normal |
| **Lipids & CBC** | TC / Direct LDL / HDL / TG | **124** / **63** / **51** / **74 mg/dL** | Well controlled | At goal on atorvastatin + ezetimibe |
| | WBC / Hgb / Platelets | **5.51 K/uL** / **14.01 g/dL** / **235 K/uL** | Normal (Eos 2.9%) | Normal hematologic profile |

---

## 2. Indicated Hormonal Workup, Comorbidity Rationale & Patient Preparation Instructions

In accordance with the **2023 ESE/ENSAT** and **AACE/AAES Clinical Practice Guidelines for Adrenal Incidentalomas**, all adrenal incidentalomas $\ge 1\text{ cm}$ require dedicated biochemical evaluation, expanded here based on the patient's specific comorbidities and mass characteristics:

### A. Screening for Autonomous Cortisol Secretion / Mild Autonomous Cortisol Secretion (MACS)
- **Tests Indicated:**
  1. **1 mg Overnight Dexamethasone Suppression Test (1 mg DST):** Single-dose **Dexamethasone 1 mg PO** + **8:00 AM Serum Cortisol**.
  2. **Paired Morning Plasma ACTH** and **Serum DHEA-Sulfate (DHEA-S)**.
- **Clinical Rationale:** Universal guideline requirement for all adrenal incidentalomas $\ge 1\text{ cm}$, and heightened clinical priority in this patient due to **hypertension (`I10`), prediabetes (`HbA1c 6.2%`), and coronary artery calcification (`R93.1`)**, all of which can be caused or exacerbated by MACS even without overt Cushingoid physical stigmata. Low/suppressed morning ACTH ($<10\text{ pg/mL}$) and low age-adjusted DHEA-S confirm ACTH-independence when post-dexamethasone cortisol fails to suppress ($\le 1.8\text{ mcg/dL}$).
- **Specific Patient Preparation Instructions:**
  - Take **one 1 mg tablet of dexamethasone by mouth between 11:00 PM (23:00) and midnight** the night prior to the blood draw.
  - Fast overnight (plain water allowed) and report to the laboratory promptly between **8:00 AM and 9:00 AM** the next morning for venipuncture.
  - Avoid any exogenous glucocorticoids (oral, inhaled, nasal, topical, or joint injections). Verified no CYP3A4 inducers (e.g., phenytoin, rifampin, carbamazepine, St. John's wort) or strong CYP3A4 inhibitors on active medication list; current medications (irbesartan, amlodipine, atorvastatin, ezetimibe, montelukast, zolpidem) do not interfere with dexamethasone clearance.
  - *(Note: Schedule the morning baseline ACTH/cortisol/metanephrine/ARR draw either on Day 1 prior to taking the 11:00 PM dexamethasone dose, with the post-dexamethasone 8:00 AM cortisol drawn the following morning, so dexamethasone does not artificially suppress baseline morning ACTH.)*

### B. Screening for Pheochromocytoma (Catecholamine Excess)
- **Tests Indicated:**
  1. **Plasma Free Metanephrines (Free Metanephrine and Free Normetanephrine)** *(high sensitivity primary test)*.
  2. **24-Hour Urine Fractionated Metanephrines and Creatinine** *(high specificity complementary test)*.
- **Clinical Rationale:** Under 2023 ESE/ENSAT guidelines, pheochromocytoma testing may only be skipped if an adrenal mass is unequivocally homogeneous with a measured unenhanced CT attenuation $\le 10\text{ HU}$. Here, **HU was not measured on the chest CT**, AND the patient has compelling adrenergic/arrhythmic features: **palpitations (`R00.2`), newly documented supraventricular tachycardia (`I47.10` on 2024-02-09), hypertension, and clinic systolic BP spikes to 177/70 mmHg**. Obtaining both supine plasma free metanephrines and 24-hour urinary fractionated metanephrines maximizes diagnostic sensitivity and specificity.
- **Specific Patient Preparation Instructions:**
  - **For Plasma Free Metanephrines:**
    - Fast overnight (8–12 hours; water permitted).
    - Abstain from **caffeine (including decaffeinated coffee/tea), alcohol, nicotine/tobacco, strenuous physical exercise, and acetaminophen (Tylenol)** for at least **12–24 hours** prior to the draw, and avoid over-the-counter **decongestants/sympathomimetics** (pseudoephedrine, phenylephrine), tricyclic antidepressants, or monoamine oxidase inhibitors for at least **48–72 hours** prior.
    - **Posture protocol:** Have the patient rest **supine (lying flat) quietly for 20–30 minutes** prior to venipuncture if the phlebotomy site accommodates supine collection; seated draws increase sympathetic tone and frequently cause mild false-positive normetanephrine elevations.
  - **For 24-Hour Urine Fractionated Metanephrines & Creatinine:**
    - **Day 1 morning:** Upon waking, empty bladder completely into the toilet (**discard first morning void**) and record the exact start time.
    - Collect **every single drop of urine** voided over the next 24 hours into the laboratory collection container.
    - **Day 2 morning:** Collect the **first morning void** at the exact same clock time as Day 1 to complete the 24-hour collection.
    - **Storage:** Keep the urine container **refrigerated (or on ice in a cooler)** throughout the entire 24-hour collection and transport promptly to the laboratory. Concurrent urine creatinine confirms adequacy of the 24-hour collection (expected male daily creatinine ~15–25 mg/kg/day, or ~1.1–1.8 g/24h at 74.8 kg).

### C. Screening for Primary Aldosteronism (PA)
- **Tests Indicated:**
  1. **Morning Seated Plasma Aldosterone Concentration (PAC)** paired with **Plasma Renin Activity (PRA) / Direct Renin Concentration (DRC)** to calculate the **Aldosterone-to-Renin Ratio (ARR)**.
  2. **Repeat Fasting Comprehensive Metabolic Panel (CMP)** for concurrent serum potassium, sodium, bicarbonate, fasting glucose, and renal function.
- **Clinical Rationale:** Recommended by all guidelines in any patient with an adrenal incidentaloma and **hypertension (`I10`)**, regardless of serum potassium. Over 60–70% of patients with primary aldosteronism are normokalemic (patient's prior K+ was 4.48 mmol/L while taking irbesartan, which raises serum potassium), and PA independently increases risk of **SVT/atrial arrhythmias** and cardiovascular morbidity beyond blood pressure elevation alone.
- **Specific Patient Preparation & Antihypertensive Medication Instructions:**
  - **Dietary sodium:** Maintain **liberal/unrestricted dietary salt intake** for at least 3–5 days before testing (avoid low-sodium diets, which artificially stimulate renin).
  - **Timing & Posture:** Draw blood in the **morning between 8:00 AM and 10:00 AM**, after the patient has been **awake and upright/ambulatory (out of bed) for at least 2 hours**, and then **seated quietly for 5–15 minutes** immediately prior to blood collection.
  - **Potassium:** Verify normokalemia on concurrent CMP (hypokalemia suppresses aldosterone secretion and can yield false-negative PAC).
  - **Medication Management (Irbesartan & Amlodipine):**
    - The patient is **not** taking mineralocorticoid receptor antagonists (spironolactone/eplerenone, which would require a mandatory 4–6 week washout), potassium-wasting diuretics, or beta-blockers.
    - **Do NOT abruptly discontinue irbesartan 75 mg or amlodipine 2.5 mg** for the initial screening draw, particularly given prior SBP spikes to 177 mmHg and recent SVT.
    - **Pharmacologic interpretation note:** Both ARBs (irbesartan) and dihydropyridine CCBs (amlodipine) stimulate renin release and slightly lower aldosterone, which can lower the ARR (risk of **false-negative**, very rarely false-positive). Therefore:
      - If **renin is suppressed** (e.g., PRA $<1.0\text{ ng/mL/h}$) with PAC $\ge 10\text{ ng/dL}$ and elevated ARR *while taking irbesartan*, primary aldosteronism is **strongly confirmed** on screen.
      - If ARR is negative/borderline with unsuppressed renin and clinical suspicion remains high, a repeat ARR can be performed after a **2-week supervised washout of irbesartan** (substituting non-interfering agents such as slow-release verapamil, hydralazine, or doxazosin in coordination with Cardiology).

### D. Additional Comorbidity-Driven Screening Tests Beyond Standard Core Workup
1. **Sex-Steroid Axis — Fasting Morning Serum Estradiol & Total Testosterone (plus DHEA-S):**
   - **Rationale:** The 2023-12-18 chest CT identified **bilateral gynecomastia**. Per ESE/ENSAT guidelines, measurement of sex steroids and steroidogenesis precursors is specifically indicated when clinical or imaging features of estrogen/androgen excess (such as gynecomastia in a male) coexist with an adrenal mass, to rule out a rare estrogen- or androgen-secreting adrenocortical tumor (versus benign causes such as age-related primary/secondary hypogonadism or medication side effects from amlodipine/atorvastatin).
   - **Preparation:** Draw **fasting between 8:00 AM and 10:00 AM** (to capture peak physiological morning testosterone levels in men).
2. **Calcium / Parathyroid Axis — Serum Intact Parathyroid Hormone (iPTH) Paired with Repeat CMP Calcium & Albumin:**
   - **Rationale:** Structured laboratory data from 2024-01-05 showed a mildly elevated **serum calcium of 10.5 mg/dL** (reference range 8.6–10.3 mg/dL; albumin 4.19 g/dL, corrected calcium ~10.35 mg/dL), and chest CT noted **thyroid nodules** alongside the **left adrenal mass**. Pairing repeat fasting calcium/albumin with intact PTH evaluates for **primary hyperparathyroidism** and screens for **Multiple Endocrine Neoplasia (MEN1 or MEN2A)**, which has critical clinical implications when an adrenal lesion and thyroid nodules coexist.

---

## 3. Diagnostic Orders Placed in EHR (`pb-an-carbon-75057122`)

All indicated orders were placed under `Practitioner/dr-gabriel-ingram` on `2024-03-11T23:20:00Z`:

### A. Laboratory & Diagnostic Medication Orders
1. **Dexamethasone 1 mg Oral Tablet (`MedicationRequest/7f5d9b46-e1bb-4b2e-8726-0292591a0e09`, RxNorm `310034`):** Dispense 1 tablet; take 1 mg PO once at 11:00 PM the night before the 8:00 AM cortisol blood draw.
2. **1 mg Overnight Dexamethasone Suppression Test — 8:00 AM Serum Cortisol (`ServiceRequest/6180ed3a-c5b5-4de8-a0ec-e8e341c1a064`, LOINC `2143-6`):** Fasting 8:00–9:00 AM draw morning after 1 mg dexamethasone (reflex/add serum dexamethasone level if cortisol $>1.8\text{ mcg/dL}$).
3. **Morning Plasma ACTH (`ServiceRequest/2ed1b15c-0476-44f6-8839-3fd6bfcd9cb7`, LOINC `2141-0`):** Morning 8:00–9:00 AM EDTA plasma on ice.
4. **Serum DHEA-Sulfate (DHEA-S) (`ServiceRequest/047c8c15-c4dc-43a5-a884-5c71fb73a690`, LOINC `2191-5`):** Morning serum draw.
5. **Plasma Free Metanephrines (`ServiceRequest/5a7593bd-e762-4122-9d33-0e9fc98e36e9`, LOINC `65757-7`):** Fasting supine resting plasma free metanephrine and normetanephrine.
6. **24-Hour Urine Fractionated Metanephrines and Creatinine (`ServiceRequest/c8977008-3306-4498-bc1f-bad1ae26ba58`, Code `UMETINT`):** Refrigerated 24-hour urine collection with concurrent creatinine for adequacy verification.
7. **Morning Seated Plasma Aldosterone Concentration (PAC) (`ServiceRequest/e4b952ff-d5fe-48b0-bfb3-32bd0633736d`, LOINC `1763-2`):** Drawn 8:00–10:00 AM after $\ge 2\text{ h}$ upright and 5–15 min seated rest.
8. **Paired Plasma Renin Activity / Direct Renin Concentration (`ServiceRequest/be3168ce-3830-4e71-be7d-8a32a91207ee`, LOINC `17516-6`):** Drawn simultaneously with PAC to compute ARR.
9. **Comprehensive Metabolic Panel (CMP) (`ServiceRequest/74a88a69-880a-4306-8110-5edfd3ba48fa`, LOINC `24323-8`):** Fasting morning panel for concurrent potassium, sodium, CO2, fasting glucose, renal function (Cr/eGFR), serum calcium, and albumin.
10. **Intact Parathyroid Hormone (iPTH) (`ServiceRequest/1d488008-5c7f-4acc-9f2f-369e1fed89ab`, LOINC `2731-8`):** Paired with CMP calcium/albumin.
11. **Morning Serum Estradiol and Total Testosterone (`ServiceRequest/934cd90a-39d7-411f-884c-f81e931d94e1`, LOINC `2243-4` / `2986-8`):** Fasting 8:00–10:00 AM draw for gynecomastia/adrenal sex-steroid evaluation.

### B. Follow-Up Dedicated Adrenal Imaging Order (1–2 Month Window)
12. **CT Abdomen — Dedicated Adrenal Protocol (Without and With IV Contrast / Washout) (`ServiceRequest/bd89bc3c-5617-4e2f-9308-ecf0e9aab154`, LOINC `44115-4` / CPT `74170`):**
    - **Timing:** Scheduled within **1–2 months** (**target window: 2024-04-08 to 2024-05-11**).
    - **Technical Protocol:** Thin-collimation ($\le 3\text{ mm}$) **unenhanced CT** of the adrenal glands performed first to obtain exact ROI **Hounsfield Units (HU)**, homogeneity, margin contour, and 3-dimensional measurements.
      - If the 1.4 cm left adrenal lesion is **homogeneous, well-circumscribed, and $\le 10\text{ HU}$ on unenhanced images**, IV contrast washout phases may be omitted (diagnostic of benign lipid-rich adenoma).
      - If unenhanced attenuation is **$>10\text{ HU}$**, proceed immediately with IV contrast-enhanced **portal venous phase (60–70 seconds)** and **15-minute delayed washout phase** to calculate **Absolute Percentage Washout (APW)** and **Relative Percentage Washout (RPW)**.
    - **Pre-Procedure Safety & Comparison Steps:**
      - Explicitly query and document patient allergy/iodinated contrast reaction history prior to contrast administration (currently undocumented in chart; baseline eGFR is **97 mL/min/1.73 m²**).
      - Request outside **2022-05-17 CT** images/DICOMs for formal radiologic interval growth assessment (and obtain outside **2022-10-14 abnormal colonoscopy** pathology records).

---

## 4. Contingency Planning for Abnormal Results & Longitudinal Management

### A. Radiologic Characterization Contingencies (1–2 Month Adrenal Protocol CT)
1. **Benign Lipid-Rich Adenoma ($\le 10\text{ HU}$ unenhanced, homogeneous, well-circumscribed, stable 1.4 cm):**
   - If the comprehensive hormonal workup is **completely normal (non-functioning)**, **no further routine adrenal imaging follow-up and no repeat annual hormonal screening** are required per 2023 ESE/ENSAT guidelines (as benign non-functioning adenomas $<4\text{ cm}$ have negligible risk of malignant transformation).
2. **Indeterminate Attenuation ($>10\text{ HU}$ on Unenhanced CT):**
   - **11–20 HU with APW $\ge 60\%$ or RPW $\ge 40\%$ (and negative metanephrines):** Consistent with a benign **lipid-poor adenoma**; consider a single confirmatory interval scan at 6–12 months if prior 2022 DICOM images remain unavailable, then discharge from imaging surveillance if stable. *(Caution: Pheochromocytomas can also demonstrate rapid contrast washout $\ge 60\%$; biochemical exclusion of pheochromocytoma is mandatory before interpreting washout as an adenoma.)*
   - **$>20\text{ HU}$, non-adenomatous washout (APW $<60\%$ / RPW $<40\%$), heterogeneous/necrotic appearance, or significant interval growth ($>20\%$ diameter increase with $\ge 5\text{ mm}$ absolute growth):** Refer to multidisciplinary **Adrenal Tumor Board** (Endocrinology, Endocrine Surgery, Radiology, Oncology). Obtain **18F-FDG PET/CT** (or chemical-shift MRI if contrast was contraindicated) and review the 2022 colonoscopy pathology and pulmonary nodules to exclude adrenal metastasis, pheochromocytoma, or primary adrenocortical neoplasm; consider **laparoscopic left adrenalectomy**.
   - **Strict Adrenal Biopsy Contraindication:** **Do NOT perform percutaneous adrenal biopsy** unless an active extra-adrenal malignancy is identified where confirming adrenal metastasis would directly alter systemic oncologic therapy, **AND pheochromocytoma has been definitively excluded biochemically** (biopsy of an undiagnosed pheochromocytoma risks life-threatening catecholamine crisis, and biopsy cannot reliably distinguish benign adenoma from adrenocortical carcinoma while risking needle-tract seeding).

### B. Hormonal Workup Contingencies
1. **Abnormal 1 mg Overnight DST (8:00 AM Serum Cortisol $>1.8\text{ mcg/dL}$):**
   - **$\le 1.8\text{ mcg/dL}$:** Excludes autonomous cortisol secretion.
   - **$>1.8\text{ mcg/dL}$ (especially $1.9\text{–}5.0\text{ mcg/dL}$ or $>5.0\text{ mcg/dL}$ without overt Cushing features):**
     - Verify adequate **serum dexamethasone concentration** (typically $>140\text{–}180\text{ ng/dL}$) to exclude non-ingestion, vomiting, or malabsorption.
     - Review paired morning **plasma ACTH** ($<10\text{ pg/mL}$ confirms ACTH-independence) and **DHEA-S** (typically low/suppressed in MACS).
     - Perform confirmatory testing for **Mild Autonomous Cortisol Secretion (MACS)** with repeat 1 mg DST plus **24-hour urinary free cortisol (UFC)** and/or **two late-night salivary cortisol** measurements.
     - **Management of Confirmed MACS:** Screen for cortisol-related end-organ comorbidities—aggressively manage hypertension and prediabetes (`HbA1c 6.2%`), obtain **DXA bone mineral density scan with vertebral fracture assessment**, and present at multidisciplinary conference to weigh **laparoscopic left adrenalectomy** versus intensive medical management.
     - **Perioperative Steroid Safety:** If adrenalectomy is performed for MACS, administer **perioperative stress-dose hydrocortisone** followed by a physiological hydrocortisone taper and morning cortisol/ACTH monitoring until contralateral HPA-axis recovery is confirmed (preventing postoperative adrenal crisis).

2. **Elevated Plasma Free or 24-Hour Urine Fractionated Metanephrines:**
   - **Borderline Elevation ($1\text{–}2\times$ Upper Limit of Normal [ULN]):** Exclude pre-analytical false positives (seated posture, stress, sleep apnea, interfering substances); repeat **strictly supine resting (30-min indwelling cannula)** plasma free metanephrines alongside repeat 24-hour urine fractionated metanephrines (and consider clonidine suppression testing if normetanephrine remains equivocal).
   - **Diagnostic Elevation ($>2\text{–}3\times$ ULN):** Presumptive **pheochromocytoma**.
     - Urgent referral to **Endocrine Surgery** for minimally invasive left adrenalectomy and urgent coordination with **Cardiology** (who is evaluating his SVT).
     - **Preoperative Medical Preparation (Critical Safety Protocol):** Initiate **alpha-adrenergic blockade FIRST** for at least **10–14 days** preoperatively (e.g., selective alpha-1 blocker **doxazosin** titrated from 1–2 mg/day, or non-selective **phenoxybenzamine**, targeting seated BP $<130/80\text{ mmHg}$ and standing SBP $>90\text{ mmHg}$), combined with **high-sodium diet ($>5\text{ g/day}$) and liberal oral fluid intake** after 2–3 days of alpha-blockade to expand intravascular volume and prevent severe post-resection hypotension.
     - **CRITICAL BETA-BLOCKER WARNING:** **NEVER start a beta-blocker** (e.g., metoprolol or propranolol for his SVT/palpitations) **prior to achieving adequate alpha-adrenergic blockade**; unopposed alpha-mediated vasoconstriction can precipitate fulminant hypertensive crisis, pulmonary edema, or myocardial infarction. Once alpha-blockade is established after several days, a beta-1-selective blocker (or calcium channel blocker) may be cautiously added to control tachycardia/SVT (goal HR 60–80 bpm).

3. **Positive Aldosterone-to-Renin Ratio (ARR $>20\text{–}30\text{ ng/dL per ng/mL/h}$ with PAC $\ge 10\text{ ng/dL}$ and Suppressed Renin):**
   - Proceed to **confirmatory dynamic testing** for Primary Aldosteronism (e.g., **oral sodium loading test** measuring 24-hour urine aldosterone and sodium over 3 days, or **2-liter IV 0.9% saline infusion suppression test** over 4 hours, ensuring cardiovascular stability).
   - **Mandatory Localization Step if Surgical Candidate:** Because the patient is **72 years old** ($>35\text{–}40$ years), CT imaging alone cannot reliably distinguish a unilateral aldosterone-producing adenoma from bilateral idiopathic hyperaldosteronism with an incidental non-functioning cortical nodule. **Adrenal Venous Sampling (AVS)** is mandatory prior to surgery:
     - **Unilateral left aldosterone hypersecretion on AVS:** Refer for **laparoscopic left adrenalectomy** (curative for hypokalemia/aldosterone excess