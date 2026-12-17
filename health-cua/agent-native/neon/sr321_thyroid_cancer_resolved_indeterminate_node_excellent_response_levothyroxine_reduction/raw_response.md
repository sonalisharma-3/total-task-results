I have reviewed the chart for **Lea Dickinson** (`Patient/sr-321`, MRN `SYN-3178675`), determined the response to therapy and TSH target, adjusted her levothyroxine regimen, ordered follow-up thyroid function testing, and signed the clinical assessment and plan note on branch `hcua-an-neon-3fa56ede`.

---

### 1. Clinical History Summary
* **Surgical Pathology & Initial Risk of Recurrence:**
  * **2021-01-18:** Total thyroidectomy with central neck dissection. Classic papillary thyroid carcinoma (PTC), 2.4 cm, right lobe; microscopic extrathyroidal extension into perithyroidal soft tissue; negative margins; **4 of 7 central lymph nodes involved** (largest metastatic focus 0.6 cm); no lateral neck disease on preoperative ultrasound; parathyroid function preserved.
  * **Initial ATA Risk of Recurrence:** **ATA Intermediate Risk**.
  * **2021-03-22:** Radioactive iodine (RAI) ablation **100 mCi** after rhTSH; post-therapy scan showed thyroid bed uptake only.
* **Surveillance Over Time (Tg, TgAb, Imaging, Cytology):**
  * No lymph node FNA/cytology was performed.
  * **2023-11-06:** TSH **0.08 mIU/L** on levothyroxine 137 mcg daily (started 2022-06-06; previously 125 mcg daily); unstimulated Tg **0.3 ng/mL**; TgAb negative; neck US showed an **indeterminate 7 mm round left level IV lymph node** without fatty hilum. Because of this indeterminate response, TSH was temporarily kept <0.1 mIU/L pending 6-month reassessment.
  * **2024-05-20 (Most Recent):**
    * **Neck Ultrasound:** Thyroidectomy bed negative for nodule or mass. Previously indeterminate left level IV lymph node regressed to **4 mm short axis, oval, with preserved echogenic fatty hilum (benign reactive appearance)**. No suspicious cervical lymph nodes.
    * **Thyroglobulin & TgAb:** Unstimulated serum **Tg < 0.1 ng/mL** (undetectable; functional sensitivity 0.1 ng/mL); **TgAb < 1.0 IU/mL (negative)**.
* **Current Regimen, Thyroid Function, Weight, Cardiac & Bone Health:**
  * **Regimen & Adherence:** Levothyroxine sodium **137 mcg PO once daily** at 06:00 fasting with water (≥60 min before food), confirmed adherent, no calcium/iron/biotin supplements.
  * **Labs (2024-05-28):** **TSH 0.06 mIU/L** (low; ref 0.4–4.0), **Free T4 1.72 ng/dL** (upper-normal; ref 0.8–1.8), **Calcium 9.4 mg/dL** (normal; ref 8.6–10.3).
  * **Vitals & Anthropometrics (2024-05-20):** Weight **66 kg**, height **163 cm** (BMI 24.8 kg/m²), resting HR **74 /min** (regular, no arrhythmia). Asymptomatic (no palpitations, tremor, heat intolerance, or chest pain).
  * **Bone Health & Comorbidities:** 2023 DXA normal (femoral neck **T-score −0.6**). Never smoker; prediabetes. Allergies are **not documented** in the EHR (do not assume NKDA; confirm with patient).

---

### 2. Response Classification & TSH Goal (ATA 2015)
* **Dynamic Response to Therapy:** **Excellent Response** (negative neck imaging with resolution of the previously indeterminate node to a benign reactive 4 mm node, undetectable unstimulated Tg < 0.1 ng/mL, negative TgAb < 1.0 IU/mL).
* **Corresponding TSH Target:** **0.5–2.0 mIU/L** (low-normal reference range per ATA 2015 guidelines for initial intermediate-risk PTC after achieving an excellent response).
* **Assessment:** Current TSH of **0.06 mIU/L** (with upper-normal Free T4 of 1.72 ng/dL) **does not meet target**; she is over-suppressed (<0.1 mIU/L), exposing her to avoidable long-term cardiovascular (atrial fibrillation) and skeletal (bone loss) risk without oncologic benefit.

---

### 3. Management Plan & Dose Arithmetic
* **Dose Decision:** **Reduce levothyroxine from 137 mcg daily to 112 mcg PO once daily.**
* **Arithmetic:**
  * Current dose: $137\text{ mcg/day} = 959\text{ mcg/week} = \mathbf{2.08\text{ mcg/kg/day}}$ (for 66 kg).
  * Expected euthyroid replacement dose (post-total thyroidectomy + RAI): $1.6\text{–}1.7\text{ mcg/kg/day} \times 66\text{ kg} = \mathbf{105.6\text{–}112.2\text{ mcg/day}}$.
  * Dose reduction: $137 - 112 = \mathbf{-25\text{ mcg/day}}$ ($-175\text{ mcg/week}$, from 959 to 784 mcg/week) = **18.2% reduction** (within the standard 15–20% step-down when relaxing TSH from <0.1 to 0.5–2.0 mIU/L).
  * New weight-based dose: $112 / 66 = \mathbf{1.70\text{ mcg/kg/day}}$ (nearest standard commercial tablet strength; stepping to 125 mcg would be only an 8.8% reduction to 1.89 mcg/kg/day and likely remain over-suppressed, while 100 mcg would be a 27.0% drop risking hypothyroidism).
* **Follow-Up Plan:**
  * Recheck **TSH** and **Free T4** in **6–8 weeks** (~2024-07-15 to 2024-07-29) to confirm TSH within 0.5–2.0 mIU/L.
  * Continue routine oncologic surveillance with next neck ultrasound and serum Tg/TgAb in **12 months** (May 2025).
  * Instruct patient to stop 137 mcg tablets, start 112 mcg daily using the same fasting morning routine, report any hypothyroid or hyperthyroid symptoms, and verify allergy status.

---

### 4. Persisted EHR Orders & Documentation (Verified on `hcua-an-neon-3fa56ede`)
| Action | Resource Reference | Status |
| :--- | :--- | :--- |
| **Discontinue prior levothyroxine 137 mcg daily** | `MedicationRequest/sr-321-med-1` | `stopped` (discontinued, v3) |
| **Order levothyroxine sodium 112 mcg PO once daily** | `MedicationRequest/bc807cfd-d9f2-464c-9b66-e4ed3f90f4fa` | `ordered` (signed physician order, v1) |
| **Order follow-up TSH (LOINC 3016-3) in 6–8 weeks** | `ServiceRequest/1a62bd6a-b49c-4ccf-bb7b-5479e86b5583` | `active` (v1) |
| **Order follow-up Free T4 (LOINC 3024-7) in 6–8 weeks** | `ServiceRequest/77f0637b-108b-48e2-8f34-2e3d4c3d38c8` | `active` (v1) |
| **Signed clinical assessment & plan note** | `DocumentReference/bc64312b-46f8-42f7-a483-f4fa267417e5` | `current` / `final` (signed by Ottavia Brennecke, MD, v2) |

*(Note: No open `Task` inbox items were present in the EHR for this patient, and `Observation/sr-321-obs-1` is flagged abnormal `L` rather than critical `LL`/`HH` so no critical-result acknowledgment was required.)*