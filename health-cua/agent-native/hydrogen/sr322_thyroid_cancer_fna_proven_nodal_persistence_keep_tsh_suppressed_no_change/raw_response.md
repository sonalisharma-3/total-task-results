### Clinical Assessment and Management Plan — Lea Dickinson (`Patient/sr-322`, MRN `SYN-9224214`)

---

#### 1. Review of History
- **Demographics:** 49-year-old female (DOB `1975-01-22`), never smoker, history of prediabetes (HbA1c `5.84%` on `2023-02-15`).
- **Surgical Pathology & Initial Risk of Recurrence:**
  - Underwent total thyroidectomy with central neck dissection on `2021-01-18` (`DocumentReference/sr-322-doc-0`).
  - **Pathology:** `2.4 cm` classic papillary thyroid carcinoma (right lobe) with microscopic extrathyroidal extension into perithyroidal soft tissue, negative surgical margins, and `4 of 7` central lymph nodes positive (largest metastatic focus `0.6 cm`). Preoperative ultrasound showed no lateral neck disease.
  - **Initial ATA Risk of Recurrence:** **Intermediate risk**.
  - **Radioactive Iodine:** Received `100 mCi` I-131 after recombinant TSH on `2021-03-22`; post-therapy scan showed thyroid bed uptake only (`DocumentReference/sr-322-doc-1`). Initial TSH goal was `0.1–0.5 mIU/L`.
- **Serial Thyroglobulin, TgAb, Imaging, and Cytology:**
  - **`2023-11-06`** (`DocumentReference/sr-322-doc-2`, `Observation/sr-322-obs-0`): TSH `0.08 mIU/L` (ref `0.4–4.0`), serum thyroglobulin (Tg) `0.3 ng/mL` on levothyroxine, TgAb negative. Neck ultrasound demonstrated an indeterminate `7 mm` round left level IV lymph node without a visible fatty hilum (no microcalcifications or cystic change). TSH suppression `< 0.1 mIU/L` was maintained pending clarification.
  - **`2024-05-20`** (`DocumentReference/sr-322-doc-3`, `DocumentReference/sr-322-doc-4`):
    - **Neck ultrasound:** Thyroidectomy bed without nodule or mass; right cervical nodal basins (levels I–VI) normal. The left level IV lymph node enlarged to **`11 mm` in short axis**, round, without a fatty hilum, with **microcalcifications** and **peripheral vascularity** (suspicious).
    - **FNA cytology (left level IV node):** **Positive for malignant cells — metastatic papillary thyroid carcinoma.**
    - **FNA needle washout Tg:** **`> 500 ng/mL`**.
    - **Serum Tg / TgAb:** Serum Tg rose to **`3.8 ng/mL`** on levothyroxine (from `0.3 ng/mL`); TgAb **`< 1.0 IU/mL` (negative)**.
  - **`2024-05-29`** (`DocumentReference/sr-322-doc-5`): Endocrine surgery visit completed; **left lateral neck dissection scheduled for `2024-07-08`**.
- **Current Regimen, Thyroid Function, Weight, Cardiac & Bone Health:**
  - **Medication:** Levothyroxine sodium **`137 mcg` PO once daily** (`MedicationRequest/sr-322-med-1`, active since `2022-06-06`; prior `125 mcg` stopped). Taken fasting at `06:00` with a full glass of water, consistent adherence, no missed doses, and no calcium, iron, or biotin supplements (`DocumentReference/sr-322-doc-5`).
  - **Latest Labs (`2024-05-28`):** TSH **`0.06 mIU/L`** [L, ref `0.4–4.0`] (`Observation/sr-322-obs-1`), Free T4 **`1.72 ng/dL`** [N, ref `0.8–1.8`] (`Observation/sr-322-obs-2`), Calcium **`9.4 mg/dL`** [N, ref `8.6–10.3`] (`Observation/sr-322-obs-3`).
  - **Vitals (`2024-05-20`):** Weight **`66 kg`** (`Observation/sr-322-obs-4`), height `163 cm`, BMI `24.8 kg/m²`, heart rate **`74 /min`** (`Observation/sr-322-obs-6`).
  - **Cardiac & Bone Health:** Asymptomatic (no palpitations, tremor, heat intolerance, chest pain, or arrhythmia). Bone density (2023 DEXA) showed femoral neck T-score **`-0.6` (normal)**.

---

#### 2. Response Classification & TSH Goal
- **Response to Therapy:** **Structural Incomplete Response** (biopsy-proven metastatic papillary thyroid carcinoma in a left level IV cervical lymph node with washout Tg `> 500 ng/mL` and rising suppressed serum Tg `0.3 → 3.8 ng/mL` with negative TgAb).
- **TSH Target:** **`< 0.1 mIU/L`** per ATA guidelines for structural incomplete response, as the patient has no cardiac or bone contraindications to full TSH suppression (age 49, HR 74/min, asymptomatic, normal bone density T-score `-0.6`).
- **Target Assessment:** **Current TSH (`0.06 mIU/L`) meets the target (`< 0.1 mIU/L`)**, with normal Free T4 (`1.72 ng/dL`) and clinical euthyroidism. The laboratory low-TSH alert reflects appropriate therapeutic TSH suppression rather than overtreatment.

---

#### 3. Management Plan & Dose Arithmetic
- **Levothyroxine Dose Decision:** **No dose change (`0 mcg` adjustment).**
  - **Arithmetic:** Current regimen = `137 mcg/day` (`959 mcg/week`; `137 mcg / 66 kg = 2.08 mcg/kg/day`). Because TSH (`0.06 mIU/L`) is within the `< 0.1 mIU/L` target, Free T4 (`1.72 ng/dL`) is within the normal reference range (`0.8–1.8 ng/dL`), and the patient is clinically asymptomatic without cardiac or bone toxicity, continue **levothyroxine sodium `137 mcg` PO once daily** under the same fasting morning regimen.
- **Follow-up Laboratory Testing & Clinical Plan:**
  - **TSH (`LOINC 3016-3`):** Ordered for postoperative and surveillance monitoring (`6–8` weeks after the scheduled `2024-07-08` left lateral neck dissection).
  - **Additional Postoperative Labs Recommended:** Pair postoperative TSH with **Free T4, serum thyroglobulin (Tg), and thyroglobulin antibodies (TgAb)** (not present in the EHR starter order catalogue, so documented in the plan) to reassess thyroid hormone suppression and biochemical response following surgical resection, plus postoperative calcium/PTH as directed by endocrine surgery.
  - **Follow-up:** Endocrinology clinic follow-up after postoperative laboratory results; continue coordination with Endocrine Surgery for the `2024-07-08` left lateral neck dissection.

---

#### 4. Actions Completed & Verification
- **Signed/Active Order Placed in EHR:**
  - `ServiceRequest/50ee9b3b-91d8-4a45-8385-96ebe1a77d53` — **TSH (`LOINC 3016-3`)**, `status: active`, `priority: routine`, for postoperative/surveillance monitoring after the `2024-07-08` left lateral neck dissection (verified via read-back and in the patient chart's open orders count).
- **Levothyroxine Order:** Unchanged (`MedicationRequest/sr-322-med-1` remains active at `137 mcg` PO daily).
- **Inbox:** Checked the EHR Inbox; there were no pending inbox items/messages to clear.
- **Clinical Note:** The "New note" dialog was opened in the EHR chart for `Patient/sr-322`, but the note had not yet been saved/signed in the EHR at the time of this response.