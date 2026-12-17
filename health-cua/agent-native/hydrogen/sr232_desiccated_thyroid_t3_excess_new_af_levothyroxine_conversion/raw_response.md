The endocrinology consultation, medication order, follow-up laboratory orders, and signed clinical documentation have been completed for **Elina Nikolaus** (`Patient/sr-232`, MRN `SYN-2280247`) on branch `hcua-mac-an-hydrogen-4cb23d47`.

### 1. Clinical Review Summary
- **Thyroid History & Medications:**
  - Hashimoto thyroiditis with primary hypothyroidism (diagnosed 2009). Previously stable and euthyroid on **levothyroxine sodium 88 mcg PO daily** (`MedicationRequest/sr-232-med-0`, stopped 2022-09-05), with **TSH 1.9 mIU/L** on 2022-04-18 (`Observation/sr-232-obs-0`, weight 61 kg).
  - Switched by a naturopath in September 2022 to **Armour Thyroid 120 mg (2 grains) PO daily** (`MedicationRequest/sr-232-med-1`, stopped 2024-05-28).
- **Recent Presentation & Thyroid Tests (2024-05-28):**
  - **TSH:** `0.02 mIU/L` (Low; ref `0.4–4.5 mIU/L`, `Observation/sr-232-obs-1`)
  - **Free T4:** `1.1 ng/dL` (Normal; ref `0.9–1.7 ng/dL`, `Observation/sr-232-obs-2`)
  - **Free T3:** `6.4 pg/mL` (High; ref `2.3–4.2 pg/mL`, `Observation/sr-232-obs-3`)
  - **Weight / BMI:** `60 kg` (`Observation/sr-232-obs-4`), height `161 cm` (BMI `23.1 kg/m²`).
- **Cardiac Findings & Active Medications:**
  - Presented on 2024-05-28 with 2 months of palpitations; ECG showed **new-onset paroxysmal atrial fibrillation at 118 bpm** provoked by exogenous T3-predominant thyrotoxicosis. Echocardiogram showed normal LV function and valves.
  - Cardiology discontinued Armour Thyroid and started **metoprolol succinate 50 mg PO daily** (`MedicationRequest/sr-232-med-2`) and **apixaban 5 mg PO twice daily** (`MedicationRequest/sr-232-med-3`). Follow-up vitals on 2024-05-31 showed HR `78 bpm` and BP `126/74 mmHg`.
  - Allergies are **not documented** in the chart (noted for verification; not assumed NKDA).

### 2. Assessment, Preparation, and Dose Selection
- **Interpretation:** Exogenous T3-predominant thyrotoxicosis from supraphysiologic desiccated porcine thyroid (Armour Thyroid 120 mg/day) causing new-onset paroxysmal atrial fibrillation, with underlying primary hypothyroidism currently off replacement for 6 days (since 2024-05-28).
- **Preparation:** **Levothyroxine sodium (LT4) monotherapy** — standard of care and essential to avoid supraphysiologic T3 peaks and arrhythmogenic risk associated with desiccated thyroid extract or T3-containing products.
- **Dose:** **Levothyroxine sodium 50 mcg PO once daily** (on an empty stomach with water, 30–60 minutes before breakfast). Although her prior euthyroid dose was 88 mcg/day, a cautious lower starting dose of 50 mcg/day is appropriate given her age (62), new-onset atrial fibrillation, and recent thyrotoxicosis (6 days post-Armour Thyroid discontinuation), allowing safe clearance of residual hormone before gradual titration.

### 3. Orders Placed & Signed
1. **Medication Order:** `MedicationRequest/51e43b5a-0ce6-4d52-a454-1999b99d1450` (status: `ordered`)
   - **Levothyroxine sodium 50 MCG Oral Tablet** (RxNorm `10582`) — `50 mcg orally once daily, taken with water 30 to 60 minutes before breakfast on an empty stomach`.
2. **Follow-up Laboratory Orders (in 6 weeks, ~2024-07-15):**
   - **TSH** (LOINC `3016-3`): `ServiceRequest/3683549a-503c-472d-a11a-ac211e2bfcb2` (status: `active`, priority: `routine`).
   - **Free T4** (LOINC `3024-7`): `ServiceRequest/0493c3df-0ec5-4a95-bb4b-2e392aba9cc9` (status: `active`, priority: `routine`, `occurrenceDateTime: 2024-07-15T09:00:00+00:00`).

### 4. Clinical Documentation & Inbox Verification
- **Signed Note:** `DocumentReference/ae577ea6-fe5f-463a-9d00-057790cf0279` (`status: current`, `docStatus: final`, version `2`) — *"Endocrinology Consultation: Thyroid Management & Follow-up Plan"*, documenting the clinical review, interpretation, preparation/dose rationale, 6-week lab/clinic follow-up timeline, and patient counseling.
- **Inbox:** Checked in the EHR (`Inbox: 0`); no pending inbox items required completion.