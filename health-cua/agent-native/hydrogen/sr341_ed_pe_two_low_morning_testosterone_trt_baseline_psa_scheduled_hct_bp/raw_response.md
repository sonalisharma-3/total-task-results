### Clinical Assessment, Actions Completed, and Management Plan

**Patient:** Wilmer Schuster (`Patient/sr-341`, MRN `SYN-6118561`, DOB `1966-05-14`, 58-year-old male)  
**Visit Date:** `2024-06-03`  
**Provider:** Anselm Kivinen-Ashby, MD (`Practitioner/dr-anselm-kivinen-ashby`), Internal Medicine  

---

### 1. Chart Review Summary
- **Vitals (`2024-06-03 08:50`):** BP `146/92 mmHg` (repeat `144/90 mmHg` after 5 minutes seated), HR `70 /min`, Weight `86 kg` (prior BMI `27.6` on `2024-05-14`; BMI `>30` in `2023-09-18`). Home BP log over the past 14 days averages `145/91 mmHg`.
- **Active Conditions:** Essential hypertension, Erectile dysfunction (since `2023-09-18`). Also lifelong premature ejaculation (ejaculation within ~1 minute of penetration since first sexual experiences).
- **Medications & Allergies:** Currently takes no prescription medications, supplements, or recreational drugs; no nitrate use. Confirms no drug allergies (no structured `AllergyIntolerance` record on file).
- **Hormone & Laboratory Results:**
  - **2024-05-14 (`08:20`, fasting):** Total testosterone `238 ng/dL` (Low; ref `264–916`), LH `3.6 mIU/mL` (Normal; `1.7–8.6`), FSH `4.4 mIU/mL` (Normal; `1.5–12.4`), Prolactin `9.1 ng/mL` (Normal; `4–15.2`), TSH `1.8 mIU/L` (Normal; `0.4–4.0`), Hemoglobin `15.2 g/dL`, Hematocrit `45.1%` (Normal; `40–50%`), Ferritin `132 ng/mL` (Normal), HbA1c `5.6%` (Normal), Creatinine `0.94 mg/dL`, eGFR `88 mL/min/1.73m²`, ALT `26 U/L` (Normal).
  - **2024-05-28 (`08:10`, fasting, LC-MS/MS):** Repeat Total testosterone `226 ng/dL` (Low; ref `264–916`).
  - **Historical Labs:** PSA `4.9 ng/mL` (`2022-08-08`, during acute bacterial prostatitis) → normalized to `1.8 ng/mL` (`2022-11-14`, benign DRE by Urology). Lipid panel (`2021-03-15`): Total cholesterol `224 mg/dL` (H), LDL `146 mg/dL` (H), HDL `44 mg/dL`, Triglycerides `170 mg/dL` (H).

---

### 2. Clinical Assessment & Treatment Decisions

1. **Secondary (Hypogonadotropic) Hypogonadism:**
   - **Interpretation:** Meets diagnostic criteria for male hypogonadism—consistent symptoms (ED, fewer morning erections, low libido, fatigue) plus **two** unequivocally low early-morning fasting total testosterone levels (`238 ng/dL` on `2024-05-14` and `226 ng/dL` on `2024-05-28`). Normal/inappropriately non-elevated LH (`3.6 mIU/mL`) and FSH (`4.4 mIU/mL`) indicate **secondary (hypogonadotropic) hypogonadism**. Normal prolactin (`9.1`), TSH (`1.8`), and ferritin (`132`) exclude hyperprolactinemia, hypothyroidism, and hemochromatosis; pituitary MRI is not indicated (total testosterone >150 ng/dL, normal prolactin/TSH, no mass-effect symptoms).
   - **Decision & Pre-TRT Testing:** Testosterone replacement therapy (TRT) is **indicated** given symptomatic confirmed hypogonadism and no plans to father more children. Before initiating TRT, a **current baseline PSA** is required (last PSA `1.8 ng/mL` on `2022-11-14` is >18 months old). Baseline hematocrit (`45.1%`) is recent and safe (`<48–50%`). TRT will be initiated at the follow-up visit once baseline PSA is confirmed normal.
   - **Counseling:** Exogenous TRT suppresses spermatogenesis/fertility (acceptable per patient's reproductive goals); discussed risks (erythrocytosis, prostate monitoring, fluid retention, acne, sleep apnea) and need for periodic Hct, PSA, and testosterone monitoring.

2. **Erectile Dysfunction:**
   - **First-Line Treatment:** **Sildenafil 50 mg oral tablet**, 1 tablet PO as needed 30–60 minutes before sexual activity (max 1 dose per 24 hours).
   - **Counseling:** Confirmed no nitrate use and good exercise tolerance (walks 5 km briskly, climbs 2 flights of stairs without symptoms). Counseled to avoid nitrates/nitric oxide donors (severe hypotension risk), take on an empty stomach for optimal absorption, limit alcohol, and seek urgent care for erection >4 hours or sudden vision/hearing loss.

3. **Lifelong Premature Ejaculation:**
   - **First-Line Treatment:** **Sertraline 50 mg oral tablet**, 1 tablet PO once daily (first-line daily SSRI pharmacotherapy), alongside behavioral techniques (stop-start and squeeze methods).
   - **Counseling:** Explained off-label daily SSRI use for PE, expected 1–3 weeks for full ejaculatory delay effect, not to discontinue abruptly, and potential side effects (GI upset, mild fatigue, mood changes).

4. **Essential Hypertension (Stage 2) & Cardiovascular Risk Assessment:**
   - **First-Line Treatment:** **Lisinopril 10 mg oral tablet**, 1 tablet PO once daily. An ACE inhibitor was selected because it is neutral/favorable for erectile function (unlike thiazide diuretics or non-selective beta-blockers, which can worsen ED).
   - **Cardiovascular Risk:** 58-year-old male, non-smoker, non-diabetic (HbA1c `5.6%`), Stage 2 hypertension (`144–146/90–92 mmHg` office; `145/91 mmHg` home average), and prior dyslipidemia (`2021-03-15`: TC `224`, LDL `146`, HDL `44`, TG `170`) → estimated 10-year ASCVD risk is intermediate (`~10–13%`). Good functional capacity (`>4 METs`, low CV risk for sexual activity). Ordered fasting **Lipid panel** and **CMP** to update 10-year ASCVD risk and guide statin discussion, plus a **repeat BMP** in 2–3 weeks to monitor creatinine and potassium on Lisinopril.

---

### 3. Orders Placed & Follow-Up Scheduled in EHR

- **Medications (`MedicationRequest`, status `ordered`):**
  - `MedicationRequest/529ad883-1ecc-4bfe-88b7-34c6d09129d3`: **Lisinopril 10 mg Oral Tablet** — `10 mg` orally once daily (Essential hypertension)
  - `MedicationRequest/0b8bf7ce-b837-4c59-8338-5ad901da23eb`: **Sildenafil 50 mg Oral Tablet** — `50 mg` orally once daily as needed 30–60 minutes before sexual activity, max 1 dose per 24 hours (Erectile dysfunction)
  - `MedicationRequest/19ca08c7-a17e-4e29-b794-e6ac4fe7a7e0`: **Sertraline 50 mg Oral Tablet** — `50 mg` orally once daily (Premature ejaculation, lifelong)

- **Laboratory Orders (`ServiceRequest`, status `active`):**
  - `ServiceRequest/2df31fb3-dc2c-4c69-8c87-4fc8e3bd9dbb`: **Prostate specific antigen (PSA)** (`LOINC 2857-1`) — baseline prior to TRT (draw fasting `2024-06-04`)
  - `ServiceRequest/02bdabbb-3072-4b77-8823-612129a1d8db`: **Lipid panel** (`LOINC 57698-3`) — fasting, for updated 10-year ASCVD risk calculation (draw fasting `2024-06-04`)
  - `ServiceRequest/e8100c30-3c7b-4abd-afcd-7d7d6dc3fcc9`: **Comprehensive metabolic panel (CMP)** (`LOINC 24323-8`) — baseline prior to Lisinopril (draw fasting `2024-06-04`)
  - `ServiceRequest/7fa71c1d-8760-41a5-ae01-86256b9ae9cb`: **Basic metabolic panel (BMP)** (`LOINC 51990-0`) — scheduled for `2024-06-21` (2–3 week post-Lisinopril creatinine/eGFR/potassium check)

- **Follow-Up Appointment (`Appointment`, status `booked`):**
  - `Appointment/318f8cf5-c335-4e1c-92bc-b53da018206b`: **Follow-up** on **`2024-06-24` at `14:00–14:30`** with Anselm Kivinen-Ashby, MD at Internal Medicine Clinic to review baseline PSA (and initiate TRT if normal), review fasting lipid panel/ASCVD risk (discuss statin therapy), recheck BP and home BP log, review repeat BMP, and assess response/tolerability of Sildenafil and Sertraline.

- **Clinical Documentation:**
  - Created the progress note in the EHR (`DocumentReference/9becae85-b95c-4b86-9b99-56caad0b81ec`, currently saved as a draft; final signature in the EHR UI was pending when the session ended).