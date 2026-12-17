### Clinical Assessment & Management Summary — Patient `Patient/sr-322` (Lea Dickinson, MRN `SYN-9224214`)

#### 1. Review of History
- **Initial Surgery, Pathology & Risk of Recurrence**:
  - **2021-01-18** (`DocumentReference/sr-322-doc-0`): Total thyroidectomy with central neck dissection. Pathology showed a **2.4 cm classic papillary thyroid carcinoma (PTC)** in the right lobe with **microscopic extrathyroidal extension** into perithyroidal soft tissue, **negative margins**, and **4 of 7 central lymph nodes positive** (largest metastatic focus **0.6 cm**); no lateral neck disease on preoperative ultrasound. Parathyroid function preserved.
  - **Initial ATA Risk of Recurrence**: **Intermediate risk**.
  - **2021-03-22** (`DocumentReference/sr-322-doc-1`): Radioactive iodine (I-131) **100 mCi** after rhTSH; post-therapy scan showed thyroid bed uptake only. Initial TSH target was 0.1–0.5 mIU/L on levothyroxine 125 mcg daily.
- **Longitudinal Thyroglobulin, Antibodies, Imaging & Cytology**:
  - **2023-11-06** (`Observation/sr-322-obs-0`, `DocumentReference/sr-322-doc-2`): TSH **0.08 mIU/L**, suppressed serum thyroglobulin (Tg) **0.3 ng/mL**, TgAb **negative**. Neck ultrasound showed a **7 mm** round left level IV lymph node without a visible fatty hilum and without microcalcifications or cystic change (indeterminate). Plan was to keep TSH <0.1 mIU/L and re-evaluate in 6 months.
  - **2024-05-20 / 2024-05-22** (`DocumentReference/sr-322-doc-3`, `DocumentReference/sr-322-doc-4`):
    - **Neck ultrasound**: Thyroidectomy bed clear (no nodule/mass); left level IV lymph node enlarged to **11 mm in short axis**, round, absent fatty hilum, with **microcalcifications and peripheral vascularity** (**suspicious**).
    - **FNA Cytopathology**: **Positive for malignant cells — metastatic papillary thyroid carcinoma**.
    - **FNA Needle Washout Tg**: **>500 ng/mL**.
    - **Serum Tg (on levothyroxine)**: **3.8 ng/mL** (markedly increased from 0.3 ng/mL in Nov 2023).
    - **Serum TgAb**: **<1.0 IU/mL (negative)**.
  - **Surgical Plan** (`DocumentReference/sr-322-doc-5`): Endocrine surgery visit completed **2024-05-29**; **left lateral neck dissection scheduled for 2024-07-08**.
- **Current Regimen, Thyroid Function, Weight, Cardiac & Bone Health**:
  - **Levothyroxine** (`MedicationRequest/sr-322-med-1`, active since 2022-06-06): **Levothyroxine sodium 137 mcg PO once daily** at 06:00 fasting with a full glass of water, 30–60 minutes before breakfast. Adherent with no missed doses; no calcium, iron, or biotin supplements.
  - **Most Recent Labs (2024-05-28)**: **TSH 0.06 mIU/L** (flagged Low vs general reference range 0.4–4.0 mIU/L), **Free T4 1.72 ng/dL** (Normal, ref 0.8–1.8 ng/dL), **Calcium 9.4 mg/dL** (Normal, ref 8.6–10.3 mg/dL).
  - **Vitals / Anthropometrics (2024-05-20)**: Weight **66 kg**, Height **163 cm** (BMI 24.8 kg/m²), Heart rate **74 /min** (regular).
  - **Cardiac & Bone Health**: Age 49 (premenopausal / <60 years), never smoker, prediabetes (HbA1c 5.84%). Asymptomatic with **no palpitations, chest pain, tremor, heat intolerance, or arrhythmia**. Normal bone mineral density (**2023 DXA femoral neck T-score -0.6**).

---

#### 2. Response Classification & TSH Goal
- **ATA Response to Therapy Classification**: **Structural Incomplete Response** (biopsy-proven metastatic PTC in an 11 mm suspicious left level IV lymph node with washout Tg >500 ng/mL and rising suppressed serum Tg from 0.3 to 3.8 ng/mL with negative TgAb).
- **ATA TSH Target**: **<0.1 mIU/L** (indefinitely in the absence of contraindications). No cardiac or skeletal contraindications are present.
- **Does Current TSH Meet Target?**: **Yes.** Current TSH of **0.06 mIU/L** appropriately meets the **<0.1 mIU/L** target, with normal Free T4 (**1.72 ng/dL**) and excellent clinical tolerance. The automated lab alert reflects the general euthyroid reference range (0.4–4.0 mIU/L) and does not represent overtreatment.

---

#### 3. Management Plan & Dose Arithmetic
- **Levothyroxine Dose Decision**: **Do not change the dose.**
  - Current regimen maintained: **Levothyroxine sodium 137 mcg PO once daily** (`137 mcg/day` = `959 mcg/week`; at `66 kg`, `137 / 66 = 2.08 mcg/kg/day`; dose change = `0 mcg/day`, `0%`).
  - Existing active prescription `MedicationRequest/sr-322-med-1` left unchanged; no new or modified levothyroxine order placed.
- **Follow-Up Laboratory Testing**:
  - No immediate repeat TSH/Free T4 is needed today since no dose adjustment was made and labs were drawn 6 days ago (2024-05-28).
  - Ordered routine postoperative surveillance labs to be drawn **6–12 weeks after the scheduled 2024-07-08 left lateral neck dissection** to reassess biochemical response and confirm continued TSH suppression (<0.1 mIU/L):
    - **TSH** (`LOINC 3016-3`): `ServiceRequest/4f1b75e6-0542-48f3-b4b2-d47eb29ee988` (active, routine)
    - **Free T4** (`LOINC 3024-7`): `ServiceRequest/887ee7c3-ed54-4a73-8469-ecd8ab42056b` (active, routine)
    - **Thyroglobulin** (`LOINC 3013-0`): `ServiceRequest/e22aa0d6-c8e9-45cf-87ae-02e3228be804` (active, routine)
    - **Thyroglobulin Antibody** (`LOINC 8098-6`): `ServiceRequest/cca06d2e-27d5-4c94-bbb9-225e43a30e79` (active, routine)

---

#### 4. Documentation & Verification
- **Signed Clinical Note**: `DocumentReference/2adb9511-0f46-4979-b4a0-d07d78c74a66` (version 2, `status: current`, `docStatus: final`, author `Practitioner/dr-ottavia-brennecke`) committed and signed on branch `hcua-an-neon-1818044b`.
- **Verification**: Confirmed via `write_log`, `notes_read`, and `meds_reconcile` that all 4 follow-up `ServiceRequest` orders are `active`, the clinical note is `final`, `MedicationRequest/sr-322-med-1` (levothyroxine 137 mcg daily) remains unchanged, and no open `Task` inbox items exist on the branch.