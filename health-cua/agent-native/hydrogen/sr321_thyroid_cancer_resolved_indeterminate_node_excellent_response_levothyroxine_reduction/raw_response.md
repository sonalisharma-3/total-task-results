### Clinical Assessment and Management Plan

**Patient:** Lea Dickinson (Patient/sr-321, MRN SYN-3178675), 49-year-old female (DOB 1975-01-22)  
**Date/Time of Review:** 2024-06-03T15:00:00+00:00  
**Provider:** Ottavia Brennecke, MD (`Practitioner/dr-ottavia-brennecke`), Endocrinology & Thyroid Cancer Clinic  

---

#### 1. Summary of Patient History & Surveillance Data

- **Surgical Pathology & Initial Risk of Recurrence:**
  - **2021-01-18:** Total thyroidectomy with central neck dissection (`DocumentReference/sr-321-doc-0`). Classic papillary thyroid carcinoma (PTC), 2.4 cm right lobe, with microscopic extrathyroidal extension into perithyroidal soft tissue, negative resection margins, and 4 of 7 central lymph nodes positive (largest focus 0.6 cm); no lateral neck disease on preoperative ultrasound; parathyroid function preserved.
  - **Initial ATA Risk Stratification:** **ATA Intermediate Risk** of recurrence.
  - **2021-03-22:** Radioactive iodine (RAI) ablation with **100 mCi** after recombinant TSH; post-therapy scan showed thyroid bed uptake only (`DocumentReference/sr-321-doc-1`).

- **Serial Thyroglobulin (Tg), Tg Antibodies (TgAb), Imaging & Cytology:**
  - **2023-11-06 (`DocumentReference/sr-321-doc-2`, `Observation/sr-321-obs-0`):**
    - TSH: **0.08 mIU/L** (L; ref 0.4–4.0)
    - Unstimulated Tg: **0.3 ng/mL** (low-level detectable); TgAb: **negative**
    - Neck ultrasound: **7 mm round left level IV lymph node** without visible fatty hilum (indeterminate). Previously classified as **Indeterminate Response**; TSH suppression < 0.1 mIU/L was maintained pending 6-month re-evaluation.
  - **2024-05-20 / 2024-05-22 (Most Recent Surveillance):**
    - **Neck ultrasound (2024-05-20, `DocumentReference/sr-321-doc-3`):** Thyroidectomy bed shows no nodule or mass. Previously indeterminate left level IV lymph node now measures **4 mm in short axis, oval, with preserved echogenic fatty hilum** and no microcalcifications, cystic change, or peripheral vascularity (**benign reactive appearance**). No suspicious cervical lymphadenopathy (levels I–VI).
    - **Thyroglobulin & TgAb (drawn 2024-05-20, `DocumentReference/sr-321-doc-4`):** Unstimulated serum Tg **< 0.1 ng/mL** (undetectable; functional sensitivity 0.1 ng/mL) and TgAb **< 1.0 IU/mL** (negative).
  - **Cytology:** None performed (not indicated given resolution to a benign reactive 4 mm node).

- **Current Regimen, Thyroid Function, Weight, Cardiac & Bone Health:**
  - **Current Regimen (`MedicationRequest/sr-321-med-1`):** Levothyroxine **137 mcg orally once daily** at 06:00, 30–60 minutes before breakfast (since 2022-06-06). Nurse telephone encounter on 2024-05-28 (`DocumentReference/sr-321-doc-5`) confirmed strict fasting adherence without missed doses or interfering supplements (no calcium, iron, or biotin).
  - **Thyroid Function & Calcium (2024-05-28, `Observation/sr-321-obs-1, 2, 3`):**
    - **TSH:** **0.06 mIU/L** (Low; ref 0.4–4.0 mIU/L)
    - **Free T4:** **1.72 ng/dL** (Normal, high-normal; ref 0.8–1.8 ng/dL)
    - **Calcium:** **9.4 mg/dL** (Normal; ref 8.6–10.3 mg/dL)
  - **Anthropometrics (2024-05-20, `Observation/sr-321-obs-4, 5`):** Weight **66 kg**, Height **163 cm** (BMI 24.8 kg/m²).
  - **Cardiac & Bone Health:** Resting heart rate **74 /min** (`Observation/sr-321-obs-6`), regular rhythm, asymptomatic (no palpitations, tremor, heat intolerance, or chest pain). **2023 DEXA** showed normal bone density (**femoral neck T-score -0.6**). Never smoked tobacco; history of prediabetes.

---

#### 2. Response Classification & TSH Goal

- **Current Response to Therapy:** **Excellent Response** (per ATA 2015 guidelines after total thyroidectomy + RAI: negative neck imaging with resolution of the prior indeterminate node to benign reactive morphology, unstimulated Tg < 0.1 ng/mL, and negative TgAb).
- **TSH Target:** **0.5–2.0 mIU/L** (low-normal range). Now that she has achieved an Excellent Response > 3 years after initial therapy, aggressive TSH suppression (< 0.1 mIU/L, which was temporarily maintained only to clarify the indeterminate node) is no longer indicated and increases unnecessary long-term risks of subclinical thyrotoxicosis (atrial fibrillation and bone mineral density loss).
- **Target Assessment:** **No — current TSH (0.06 mIU/L) does not meet target.** It is over-suppressed (< 0.1 mIU/L) with a high-normal Free T4 (1.72 ng/dL).

---

#### 3. Dose Decision, Arithmetic & Management Plan

- **Dose Decision:** **Reduce levothyroxine from 137 mcg daily to 112 mcg daily.**
  - **Arithmetic:**
    - Current dose: `137 mcg/day` (`959 mcg/week`) = `137 / 66 = 2.08 mcg/kg/day` (supraphysiologic).
    - Physiologic replacement reference for 66 kg: `~1.6 mcg/kg/day × 66 kg = 105.6 mcg/day`.
    - New dose: **112 mcg/day** (`784 mcg/week`) = `112 / 66 = 1.70 mcg/kg/day`.
    - Absolute reduction: `137 - 112 = 25 mcg/day` (`-175 mcg/week`), representing an **18.2% dose reduction** (`25 / 137 = 18.2%`), which is appropriate to raise TSH from 0.06 mIU/L into the 0.5–2.0 mIU/L target range.
- **Follow-up Plan:**
  - Repeat **TSH** in **6–8 weeks** (mid-to-late July 2024) to confirm achievement of the 0.5–2.0 mIU/L target and titrate further if needed.
  - Continue current administration instructions (112 mcg orally once daily at 06:00 fasting with water, 30–60 minutes before breakfast; avoid calcium/iron/biotin within 4 hours).
  - Continue routine annual thyroid cancer surveillance (neck ultrasound and serum Tg/TgAb in 12 months, May 2025).

---

#### 4. EHR Orders Completed & Verified

1. **Discontinued Medication:** `Levothyroxine sodium 137 MCG Oral Tablet` (`MedicationRequest/sr-321-med-1`) — transitioned to `discontinued` with documented reason (TSH over-suppression at 0.06 mIU/L in setting of excellent response to PTC therapy).
2. **New Medication Order (Sent to Pharmacy):** `Levothyroxine sodium 112 MCG Oral Tablet` (`MedicationRequest/1f804630-64cb-445b-ab96-d7625a29678b`), 112 mcg orally once daily at 06:00, 30–60 minutes before breakfast.
3. **Follow-up Laboratory Order:** `TSH · LOINC 3016-3` (`ServiceRequest/39959413-51c4-4e2f-913e-bc9f64310a30`), routine, for 6–8 weeks post-dose reduction (target TSH 0.5–2.0 mIU/L).
4. **Inbox:** Checked EHR Inbox (`0` pending items).