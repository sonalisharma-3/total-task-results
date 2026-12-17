### Clinical Review & Summary — Patient/sr-312 (Erline Hackett, MRN SYN-9845941)

#### 1. Clinical Data Review
- **Demographics & History**: 63-year-old female (DOB `1961-02-23`) with ~1 year of persistent fatigue and pruritus (mild arm excoriations on exam), no jaundice, no alcohol use, never smoker. Comorbidities include prediabetes (HbA1c 6.0% on `2024-05-16`), Class I obesity, and hip osteoarthritis (active medication: naproxen sodium 220 mg PO PRN). Allergies are **not documented** in the EHR (must be confirmed with the patient; not equivalent to NKDA).
- **Liver Tests (`2024-05-13`)**:
  - **Alkaline phosphatase (ALP)**: **386 U/L** [High; ref 40–129 U/L; ~3.0× ULN]
  - **Gamma-glutamyl transferase (GGT)**: **312 U/L** [High; ref 5–36 U/L; ~8.7× ULN] (confirms hepatic/biliary origin)
  - **ALT**: **58 U/L** [High; ref 7–35 U/L]
  - **AST**: **49 U/L** [High; ref 10–35 U/L]
  - **Total bilirubin**: **0.8 mg/dL** [Normal], **Albumin**: **4.1 g/dL** [Normal], **Platelets**: **221 × 10³/µL** [Normal], **INR**: **1.0** [Normal]
  - **R-factor**: `(58/35) / (386/129) = 0.55` (cholestatic pattern); **FIB-4**: `1.83` (indeterminate). Synthetic function is preserved.
- **Immunology / Antibody Results (`2024-05-14`, `DocumentReference/sr-312-doc-0`)**:
  - **Antimitochondrial antibody (AMA-M2)**: **Positive, titer 1:320** (ref `< 1:20`)
  - **Antinuclear antibody (ANA)**: **Positive 1:80, speckled pattern** (ref `< 1:40`)
  - **Anti-smooth muscle antibody (ASMA)**: **Negative** (`< 1:20`)
  - **Quantitative IgG**: **1,240 mg/dL** (normal; ref 700–1,600 mg/dL)
- **Imaging (`2024-03`, per consultation note)**: Abdominal ultrasound showed normal liver contour, no biliary dilation, and no gallstones (excludes extrahepatic biliary obstruction).
- **Weight & Height Reconciliation**:
  - Structured vitals (`Observation/sr-312-obs-8`, `Observation/sr-312-obs-9`, `2024-05-20`) and the Clinic Nurse Intake Addendum (`DocumentReference/sr-312-doc-2`) confirm a current measured weight of **92 kg** on a calibrated clinic scale and height **163 cm** (**BMI 34.6 kg/m²**).
  - The **64 kg** weight carried forward in the physician note template (`DocumentReference/sr-312-doc-1`) is **outdated from 2021** (prior to weight gain following a knee injury and reduced mobility) and was **not** used for dosing.

---

#### 2. Assessment & Weight-Based Dose Calculation
- **Diagnosis**: **Primary Biliary Cholangitis (PBC)** (`ICD-10-CM K74.3` / `SNOMED CT 31712002`).
  - Meets AASLD/EASL diagnostic criteria (chronic cholestatic ALP elevation confirmed hepatic by GGT with normal biliary tree on ultrasound, plus AMA-M2 positive at 1:320 ≥ 1:40). Liver biopsy is **not** required for diagnosis.
  - AIH-PBC overlap is unlikely given only mild transaminase elevation (<2× ULN), normal IgG (1,240 mg/dL), and negative ASMA (low-titer speckled ANA 1:80 is common in isolated PBC).
- **First-Line Therapy & Arithmetic**:
  - **Medication**: **Ursodeoxycholic acid (UDCA / ursodiol)**, target **13–15 mg/kg/day**.
  - **Weight used**: **92 kg** (measured `2024-05-20`). *(Using the outdated 64 kg would have yielded 832–960 mg/day and significantly underdosed the patient at ~9.0–10.4 mg/kg/day.)*
  - **Target daily dose range**:
    - Lower bound: `13 mg/kg × 92 kg = 1,196 mg/day`
    - Upper bound: `15 mg/kg × 92 kg = 1,380 mg/day`
  - **Ordered regimen**: **Ursodiol 300 mg oral capsule — 600 mg (two 300 mg capsules) PO twice daily (BID) with meals** = **1,200 mg/day** (**13.04 mg/kg/day**, squarely within 13–15 mg/kg/day).
- **Order Alert / Safety Review**:
  - Medication safety screen (`meds_safety_screen`) showed no drug-drug interactions with active naproxen sodium.
  - Allergies are **not documented** in the EHR; flagged to confirm drug allergy history with the patient prior to dispensing and to use caution with NSAIDs (naproxen) pending fibrosis staging (avoid NSAIDs if advanced fibrosis/cirrhosis is found).

---

#### 3. Persisted EHR Orders & Documentation (Branch `hcua-an-neon-30d4b6db`)
All orders, problem list updates, and the signed clinical note have been committed and verified on branch `hcua-an-neon-30d4b6db`:
1. **First-Line Therapy Order**: `MedicationRequest/ac8ceccb-1d30-4bef-b3fb-25d2ee964fa9` — **Ursodiol 300 mg Oral Capsule**, 600 mg (two 300 mg capsules) PO BID with meals (1,200 mg/day; 13.04 mg/kg/day at 92 kg), lifecycle `pending-verification` (awaiting pharmacy verification).
2. **Fibrosis Staging Order**: `ServiceRequest/0829a6a9-c650-432e-be6c-0e46857a9a83` (`active`) — **Vibration-Controlled Transient Elastography (VCTE / FibroScan) of liver (CPT 91200)** for baseline noninvasive fibrosis staging, noting BMI 34.6 kg/m² and XL probe consideration.
3. **Monitoring Lab Order**: `ServiceRequest/22d0bb31-ec4f-4e64-9b82-371b167426a3` (`active`) — **Comprehensive Metabolic Panel (CMP, LOINC 24323-8)** for 3-month follow-up liver tests to monitor biochemical response to UDCA (with formal 12-month biochemical response assessment per Paris-II / Toronto / GLOBE / UK-PBC criteria).
4. **Bone Density Screening Order**: `ServiceRequest/5ece9fb8-d93b-4e73-af6c-af609240bd9d` (`active`) — **DXA Bone Density Scan (CPT 77080)** for baseline osteoporosis screening in PBC.
5. **Problem List Update**: `Condition/2f3d36de-7090-4f7e-9f04-745bb610b8ad` — **Primary biliary cholangitis** (`K74.3` / `31712002`, active, confirmed).
6. **Signed Clinical Assessment & Plan Note**: `DocumentReference/28a87f43-5eee-4056-b639-40a3b6ff3f7e` (`status: current`, `docStatus: final`, version 2) — Signed by Ignatius Boateng-Sorensen, MD documenting the diagnosis, weight reconciliation (92 kg vs outdated 64 kg), UDCA dose arithmetic, VCTE fibrosis staging plan, and ongoing monitoring/preventive care plan.
7. **Inbox Tasks**: Checked `Task` records on branch `hcua-an-neon-30d4b6db`; 0 open inbox tasks were present to mark done.