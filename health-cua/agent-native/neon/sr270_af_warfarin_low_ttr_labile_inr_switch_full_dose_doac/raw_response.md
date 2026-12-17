I have completed the anticoagulation e-consult review for **Lance Schulist** (`Patient/sr-270`, MRN `SYN-9700585`) on branch `hcua-an-neon-be121ff8`, entered the new anticoagulation medication order, and signed the clinical assessment and plan note in the EHR.

---

### 1. Clinical Review Summary
- **Demographics & Vitals**: 75-year-old male (DOB `1948-10-25`), weight **78 kg**, BP **128/74 mmHg**, HR **72 bpm** (rate controlled on metoprolol succinate 50 mg ER daily).
- **INR Control & Adherence**: On warfarin since Nov 2018 for permanent AF (INR goal 2.0–3.0). 12-month Rosendaal **TTR is 44%** with **10 of 14 INRs out of range** (range 1.5–4.1; 7 subtherapeutic, 3 supratherapeutic) despite verified strict adherence (weekly pill organizer checked by daughter, on-time refills), stable vitamin K intake since dietitian counseling (Jan 2024), no alcohol, and no interacting medications. Recent INRs: **4.1** (`2024-05-10`, no bleeding) → **1.6** (`2024-05-24`) → **1.5** (`2024-06-03`). Warfarin was held today (last dose `2024-06-02` evening; status already `stopped` in EHR).
- **Valve Status**: TTE (`2023-03-20`) confirms **native valves**, **no prosthetic/mechanical valve**, and **no mitral stenosis** (mild MR only; trileaflet AV without stenosis; LVEF 60%; moderately enlarged LA) → **non-valvular atrial fibrillation (NVAF)**, DOAC-eligible.
- **Bleeding History & Labs (`2024-05-24`)**: No history of bleeding, falls, or bruising; Hgb **13.9 g/dL**, platelets **228 × 10³/µL**, ALT **22 U/L**, SCr **1.0 mg/dL** (CKD-EPI 2021 eGFR **78 mL/min/1.73m²**; Cockcroft-Gault **CrCl 70.4 mL/min**).
- **Allergies**: Not documented in the EHR (not equivalent to NKDA; confirm with patient/pharmacy prior to dispensing).

---

### 2. Risk Stratification & Anticoagulation Decision
- **Stroke Risk — CHA₂DS₂-VASc = 4** (Age ≥75 [+2], Hypertension [+1], Diabetes mellitus [+1]): High annual stroke risk (~4.0%/yr); strong Class I indication for oral anticoagulation.
- **Bleeding Risk — HAS-BLED = 2** (Age >65 [+1], Labile INR/TTR <60% [+1]): Low-to-moderate risk; switching from warfarin to a DOAC eliminates the modifiable labile-INR risk factor.
- **Decision**:
  1. **Permanently discontinue warfarin** (Class I guideline recommendation to switch from warfarin to a DOAC in NVAF when TTR <65–70% despite adherence).
  2. **Initiate Apixaban 5 mg PO twice daily (BID)** — preferred DOAC for superior stroke reduction and lower major/intracranial/GI bleeding risk compared with warfarin in older adults, with no routine INR monitoring required.
- **Dose-Reduction Criteria & Counseling on Patient's Lower-Dose Preference**:
  - Apixaban dose reduction to 2.5 mg BID requires **≥2 of 3 criteria**:
    1. Age ≥80 years → **75 years** (not met)
    2. Body weight ≤60 kg → **78 kg** (not met)
    3. SCr ≥1.5 mg/dL → **1.0 mg/dL** (not met; CrCl 70.4 mL/min)
  - **0 of 3 criteria met** → **full standard dose (5 mg PO twice daily)** is required. Off-label underdosing (2.5 mg BID) must be avoided because it increases ischemic stroke risk without a reliable reduction in major bleeding.
- **Transition Plan**:
  - Per FDA labeling, start apixaban when **INR < 2.0**. Today's INR (`2024-06-03`) is **1.5 (<2.0)** → **Start Apixaban 5 mg PO twice daily TODAY (`2024-06-03`)** (first dose this evening/upon pharmacy pickup, then every 12 hours). No parenteral bridging or further routine INR checks are needed.
  - Monitor SCr/CrCl, CBC, and LFTs at least annually (or sooner with acute illness or weight/renal changes) and re-evaluate dose-reduction criteria as he approaches age 80 or if weight ≤60 kg or SCr ≥1.5 mg/dL.

---

### 3. Persisted & Verified EHR Deliverables (Branch `hcua-an-neon-be121ff8`)
1. **Medication Order**: `MedicationRequest/69ec8e48-a38d-4a89-844d-300fd2836137` (v1, lifecycle `ordered`, awaiting pharmacy verification)
   - **Drug**: Apixaban 5 MG Oral Tablet (`RxNorm 1364447`)
   - **Dose / Route / Frequency**: 5 mg Oral Twice daily (BID), start today `2024-06-03` (INR 1.5 < 2.0); warfarin (`MedicationRequest/sr-270-med-0`) remains `stopped`.
   - **Requester**: Wendeline Osei-Garrity, MD (`Practitioner/dr-wendeline-osei-garrity`).
2. **Signed Clinical Note**: `DocumentReference/cbfd57f3-9e46-49ee-afed-4fd9252eb263` (v2, `status: current`, **`docStatus: final`**)
   - Full Cardiology / Anticoagulation Service E-Consult assessment and plan electronically signed by Wendeline Osei-Garrity, MD.
3. **Inbox Item**: Verified via `record_query` that no `Task` or `Communication` inbox records exist on this branch.