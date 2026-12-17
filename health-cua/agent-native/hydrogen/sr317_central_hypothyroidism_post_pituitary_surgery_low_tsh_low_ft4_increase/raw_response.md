### Clinical Review & Assessment (`Patient/sr-317`, Oliver Greenholt, MRN `SYN-3255009`)

1. **Clinical History & Etiology**
   - **Cause of Hypothyroidism:** Central (secondary) hypothyroidism and secondary adrenal insufficiency following endoscopic transsphenoidal resection (`2021-08-30`) of a 2.8 cm nonfunctioning pituitary macroadenoma (`DocumentReference/sr-317-doc-0`, `2021-09-20`).
   - **Symptoms & Exam (`2024-05-28`, `DocumentReference/sr-317-doc-1`):** Fatigue, cold intolerance, constipation, 3 kg weight gain over 6 months (89 kg → 92 kg), bradycardia (HR 58 bpm), dry skin, and delayed ankle reflex relaxation.
   - **Thyroid Function Trend:**
     - `2023-11-20`: TSH `0.08 mIU/L` (L), Free T4 `1.02 ng/dL` (N, ref `0.8–1.8 ng/dL`)
     - `2024-05-28`: TSH `0.06 mIU/L` (L), Free T4 `0.74 ng/dL` (L, ref `0.8–1.8 ng/dL`), Total Cholesterol `236 mg/dL` (H), Sodium `137 mmol/L` (N)
   - **Adherence & Interfering Medications (`2024-05-30`, `DocumentReference/sr-317-doc-2`):** Takes levothyroxine 100 mcg every morning on an empty stomach 45 minutes before breakfast with no missed doses; no calcium, iron, antacids, biotin, or new interfering medications.

2. **Assessment & Dosing Decision**
   - **Type of Hypothyroidism:** Central (secondary) hypothyroidism.
   - **Test Used for Titration:** **Serum Free T4** (not TSH). In central hypothyroidism, TSH is unreliable (remains suppressed/low despite overt hypothyroidism) and must not be used to guide dosing. Target Free T4 is the **upper half of the reference range (`1.3–1.8 ng/dL`)**.
   - **Dose Change & Rationale:** Do **not** reduce levothyroxine to 88 mcg. The patient is clinically and biochemically hypothyroid on 100 mcg daily (Free T4 `0.74 ng/dL`, overt symptoms, hypercholesterolemia) despite verified adherence. **Increase levothyroxine by 25 mcg to 125 mcg orally once daily** (~1.36 mcg/kg/day at 92 kg).
   - **Order Alerts Reviewed:** Allergies are `not-documented` in the EHR (not NKDA); no known levothyroxine allergy or drug-drug interactions were identified (`meds_safety_screen`). The prior 100 mcg order was discontinued upon ordering 125 mcg.

---

### Persisted EHR Actions (Branch `hcua-an-hydrogen-985c980e`)

- **Discontinued Prior Order:** `MedicationRequest/sr-317-med-0` (Levothyroxine sodium 100 MCG Oral Tablet) transitioned `active` → `discontinued` (version `3`).
- **New Levothyroxine Order:** `MedicationRequest/41d52f5f-322d-4282-977d-4fad7c81e589` — **Levothyroxine sodium 125 MCG Oral Tablet**, 125 mcg orally once daily on an empty stomach 30–60 minutes before breakfast (`lifecycle: ordered`, version `1`, requester `Practitioner/dr-aurelio-mbatha-sundberg`).
- **Follow-up Lab Order:** `ServiceRequest/5d2c1262-e603-4cd0-a4be-4d6027b68b29` — **Free T4** (LOINC `3024-7`), scheduled for **`2024-07-15T09:00:00+00:00`** (6 weeks post-adjustment; `status: active`, version `1`).
- **Signed Consult Note:** `DocumentReference/5eb06e5e-e5af-42a0-9864-bb073e64ac4f` — *Endocrinology e-consult: central hypothyroidism and levothyroxine titration*, signed as `final` (`status: current`, `docStatus: final`, version `3`), documenting the diagnosis, titration test/target, dose increase rationale, order alert review, hydrocortisone continuation/reconciliation note, and 6–8 week follow-up plan.