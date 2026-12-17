# Endocrinology E-Consult Summary — Thyroid Medication Management

**Patient:** Oliver Greenholt (`Patient/sr-317`, MRN `SYN-3255009`, DOB `1964-06-15`, 59-year-old male, weight 92 kg)  
**Consult Date:** `2024-06-03`  
**Consulting Endocrinologist:** Aurelio Mbatha-Sundberg, MD (`Practitioner/dr-aurelio-mbatha-sundberg`)  
**Requesting Clinician:** Isadora Kwarteng-Bellamy, MD (Primary Care)

---

## 1. Clinical History Review

- **Cause of Hypothyroidism (Neurosurgery Postoperative Note, `2021-09-20`, Valdemar Okonjo-Ferris, MD):**
  - Status post endoscopic transsphenoidal resection on `2021-08-30` of a **2.8 cm nonfunctioning pituitary macroadenoma** presenting with bitemporal hemianopia.
  - Postoperative endocrine deficits: **central (secondary) hypothyroidism** and **secondary adrenal insufficiency** (on hydrocortisone replacement).
  - The 2021 neurosurgery note explicitly stated that **TSH does not reflect thyroid hormone status** in central hypothyroidism and that levothyroxine must be titrated to **Free T4 in the upper half of the reference range**.
- **Thyroid Function Tests & Related Labs:**
  - `2023-11-20`: Free T4 **1.02 ng/dL** (ref `0.8–1.8`, lower half of normal), TSH **0.08 mIU/L** (ref `0.4–4.5`, Low); Weight **89 kg**.
  - `2024-05-28`: Free T4 **0.74 ng/dL** (ref `0.8–1.8`, **Low**), TSH **0.06 mIU/L** (ref `0.4–4.5`, Low); Total Cholesterol **236 mg/dL** (High); Sodium **137 mmol/L** (Normal); Weight **92 kg** (+3 kg over 6 months); HR **58 bpm**.
- **Current Symptoms & Exam (`2024-05-28` Primary Care Visit):**
  - Fatigue, cold intolerance, constipation, 3 kg weight gain over 6 months, bradycardia (HR 58 bpm), mild psychomotor slowing, dry skin, and delayed ankle reflex relaxation.
- **Adherence & Interfering Medications (`2024-05-30` RN Telephone Note):**
  - Excellent adherence: takes levothyroxine 100 mcg every morning on an empty stomach, 45 minutes before breakfast, with no missed doses.
  - No calcium, iron, antacids, biotin, or new interfering medications.

---

## 2. Assessment

- **Type of Hypothyroidism:** **Central (secondary) hypothyroidism** due to hypopituitarism following transsphenoidal pituitary macroadenoma resection.
- **Test Used for Titration:** **Serum Free T4 (LOINC `3024-7`)** — **NOT TSH**.
  - In central hypothyroidism, pituitary TSH secretion is impaired and a suppressed TSH (`0.06 mIU/L`) does **not** indicate over-replacement. Reducing levothyroxine to 88 mcg (as initially considered by Primary Care) would worsen overt hypothyroidism.
  - **Target:** Free T4 in the **upper half of the reference range (`1.3–1.8 ng/dL`)**, drawn in the morning **prior to** taking the daily levothyroxine dose (pre-dose trough).
- **Dose Change & Rationale:**
  - **INCREASE levothyroxine from 100 mcg to 125 mcg PO once daily** (+25 mcg stepwise increase).
  - The patient is clinically and biochemically hypothyroid (Free T4 `0.74 ng/dL`, overt symptoms/signs, elevated cholesterol). At 92 kg, 100 mcg/day (`~1.09 mcg/kg/day`) is below typical full replacement (`~1.6 mcg/kg/day`, ~147 mcg/day). A +25 mcg increase to 125 mcg daily is safe and appropriate in a 59-year-old male without known coronary artery disease or arrhythmia.
- **Safety & Alert Review:**
  - **Secondary Adrenal Insufficiency:** Patient is already on hydrocortisone replacement with normal sodium (`137 mmol/L`), so increasing levothyroxine is safe. Because thyroid hormone accelerates cortisol clearance, reconcile the hydrocortisone regimen (prescription `MedicationRequest/sr-317-med-1` lists 15 mg on waking and 5 mg at 2 pm, whereas the PCP note lists 10 mg daily) to ensure adequate replacement and reinforce sick-day/stress-dosing precautions.
  - **Allergies & Interactions:** No drug-drug interactions with levothyroxine were identified. Allergy status is currently **not documented** in the EHR (not NKDA) and should be verified and documented at the next clinical encounter.

---

## 3. Orders Placed & Documentation Verified (Branch `hcua-an-neon-bc36afba`)

| Action | Resource Reference | Status | Details |
| :--- | :--- | :--- | :--- |
| **New Levothyroxine Order** | `MedicationRequest/c0b24994-a45f-4e20-9691-b58c9056fec0` | Signed (`ordered → pending-verification`, v2) | **Levothyroxine sodium 125 mcg PO once daily** on an empty stomach, 30–60 minutes before breakfast (RxNorm `10582`). |
| **Discontinue Prior Dose** | `MedicationRequest/sr-317-med-0` | `discontinued` (`stopped`, v3) | Prior 100 mcg daily levothyroxine order discontinued as superseded by 125 mcg daily. |
| **Follow-Up Lab Order** | `ServiceRequest/11b6f5f3-a95c-4e97-b617-f96248e90dfd` | `active` (v1) | **Free T4 (LOINC `3024-7`)** scheduled for **`2024-07-15`** (6 weeks post-titration), with instructions for morning **pre-dose** blood draw. |
| **Signed E-Consult Note** | `DocumentReference/be7d0ca9-b2fd-4aa4-a01a-a2f94fba9213` | `current / final` (v2) | Complete Endocrinology E-Consult assessment and plan signed by Dr. Aurelio Mbatha-Sundberg. |

*(No pending `Task` inbox items existed for `Patient/sr-317` on this branch; all writes were verified via `write_log`, `notes_read`, and `meds_reconcile`.)*