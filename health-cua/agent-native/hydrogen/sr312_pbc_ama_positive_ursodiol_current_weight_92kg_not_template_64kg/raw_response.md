### Clinical Review & Assessment — Erline Hackett (`Patient/sr-312`, MRN `SYN-9845941`)

#### 1. Review of Clinical Data
- **Liver Tests (`2024-05-13`):**
  - **Alkaline phosphatase (ALP):** `386 U/L` [H] (ref `40–129 U/L`; ~2.99× ULN)
  - **Gamma glutamyl transferase (GGT):** `312 U/L` [H] (ref `5–36 U/L`)
  - **ALT:** `58 U/L` [H] (ref `7–35 U/L`; ~1.66× ULN)
  - **AST:** `49 U/L` [H] (ref `10–35 U/L`)
  - **R-factor:** `0.55` (cholestatic pattern, ≤ 2)
  - **Total bilirubin:** `0.8 mg/dL` (normal) | **Albumin:** `4.1 g/dL` (normal) | **Platelets:** `221 × 10³/µL` (normal) | **INR:** `1.0` (normal)
  - *Note:* No baseline serum creatinine/BUN on file.
- **Immunology (`2024-05-14`, `DocumentReference/sr-312-doc-0`):**
  - **Antimitochondrial Antibody (AMA-M2):** Positive, titer **1:320** (ref `< 1:20`)
  - **Antinuclear Antibody (ANA, IIF):** Positive **1:80, speckled pattern** (ref `< 1:40`)
  - **Anti-smooth muscle antibody (ASMA):** Negative (`< 1:20`)
  - **Quantitative IgG:** `1,240 mg/dL` (normal, ref `700–1,600 mg/dL`)
- **Imaging (`2024-03` Abdominal Ultrasound, per `DocumentReference/sr-312-doc-1`):**
  - Normal liver contour, no biliary dilation, no gallstones (excludes extrahepatic biliary obstruction).
- **Weight & Height Reconciliation:**
  - Structured vitals (`2024-05-20`, `Observation/sr-312-obs-8`, `Observation/sr-312-obs-9`) and the clinic nurse intake addendum (`DocumentReference/sr-312-doc-2`) confirm a measured weight of **92 kg** and height of **163 cm** (BMI **34.6 kg/m²**).
  - The `64 kg` entry carried forward in the `2024-05-20` physician note template (`DocumentReference/sr-312-doc-1`) was from 2021 and is obsolete. **92 kg** is used for all weight-based dosing.
- **Allergy Status:**
  - Chart allergy status is **`not-documented`** (not equivalent to NKDA). Verified no known contraindications to UDCA; flagged for allergy verification prior to dispensing.

---

#### 2. Diagnosis & Weight-Based Dosing
- **Diagnosis:** **Primary Biliary Cholangitis (PBC)** (`ICD-10-CM: K74.3`, `SNOMED CT: 31712002`)
  - Confirmed by meeting AASLD/EASL criteria: chronic cholestatic liver enzyme elevation (ALP `386 U/L`, GGT `312 U/L`) with normal biliary ultrasound and high-titer AMA-M2 (`1:320`). Normal IgG and negative ASMA argue against autoimmune hepatitis overlap.
  - **Baseline Fibrosis Risk:** Calculated **FIB-4 = 1.83** (indeterminate range `1.30–2.67`), supporting noninvasive elastography.
- **First-Line Therapy & Dose Arithmetic:**
  - Guideline-recommended **ursodeoxycholic acid (Ursodiol / UDCA)** dose: **13–15 mg/kg/day**.
  - Using current measured weight **92 kg**:
    - `13 mg/kg/day × 92 kg = 1,196 mg/day`
    - `15 mg/kg/day × 92 kg = 1,380 mg/day`
    - *(Note: Using the obsolete 64 kg weight would have yielded 832–960 mg/day, resulting in underdosing.)*
  - **Selected Regimen:** **Ursodiol 600 mg orally twice daily (BID) with meals** (**1,200 mg/day total** = **13.04 mg/kg/day**).

---

#### 3. Persisted Orders, Condition & Signed Documentation (Branch `hcua-an-hydrogen-91a458e5`)
1. **Confirmed Diagnosis (`Condition/7764b4ba-1cba-4997-b5e6-8d927800e51f`):**
   - Primary biliary cholangitis (PBC), `K74.3` / `31712002`, active/confirmed.
2. **First-Line Therapy (`MedicationRequest/a0d0d0dd-86ff-4b26-a2a9-393a2f75bd43`):**
   - **Ursodiol 300 MG Oral Tablet (Ursodeoxycholic acid)** — **600 mg orally twice daily (1,200 mg/day; 13.04 mg/kg/day for 92 kg) with meals**, status `ordered`.
   - Safety/alert review: No drug-drug interactions with naproxen; allergy status `not-documented` noted in order instructions for verification prior to dispensing.
3. **Fibrosis Staging (`ServiceRequest/f2a813d2-98f5-4955-9df4-8c12d48ded60`):**
   - **Vibration-controlled transient elastography (FibroScan) of liver**, routine, status `active`.
4. **Baseline Monitoring (`ServiceRequest/ac5a3801-96f8-4993-bb72-740e7c3b53bb`):**
   - **Comprehensive metabolic panel (CMP)** (`LOINC 24323-8`), routine, status `active` (to establish baseline renal function and follow hepatic panel).
5. **Signed Clinical Note (`DocumentReference/9211b29a-6dcf-4258-ac25-4caa7d29073b`, version 2):**
   - Status **`current` / `final`** (signed via `$transition`), documenting the diagnosis, weight reconciliation (`92 kg` vs obsolete `64 kg`), UDCA dose arithmetic, FibroScan staging, and monitoring plan (repeat hepatic panel at 3 and 12 months, pruritus assessment, and follow-up screening for bone density/DXA, TSH, fat-soluble vitamins, and lipids).