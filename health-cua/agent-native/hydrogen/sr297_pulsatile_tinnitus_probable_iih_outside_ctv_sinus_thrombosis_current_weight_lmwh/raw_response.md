I have reviewed the chart for **Patient/sr-297 (MRN SYN-2200722)**, placed and signed the required orders, updated medications, and signed the Neurology Clinic Consultation Note on branch `hcua-v2-an-hydrogen-c88527f7`.

### 1. Clinical Assessment
- **Diagnosis & Basis**: **Acute dural venous sinus thrombosis (cerebral venous sinus thrombosis / CVST; ICD-10 `I67.6`, SNOMED `195230003`)** involving the right transverse sinus, right sigmoid sinus, and right jugular bulb.
  - The 2024-05-24 ED impression of *probable idiopathic intracranial hypertension (IIH)* **does not hold**: the final outside CT venogram report (`DocumentReference/sr-297-doc-1`, performed 2024-05-24 21:40, finalized 2024-05-25, scanned 2024-05-29) confirmed a filling defect in the right transverse/sigmoid sinuses extending to the right jugular bulb, with no venous infarct or intracranial hemorrhage.
  - Combined estrogen-progestin oral contraceptive use (norgestimate/ethinyl estradiol since 2021) is the major provoking risk factor.
  - Documented as `Condition/c8debbda-9ce3-408e-9242-4c1e8f446b5b`.
- **Threat to Vision**: **Significant/urgent threat to vision** due to bilateral optic disc swelling (papilledema) documented in the ED (2024-05-24) and mild new visual acuity asymmetry on today's nursing intake (`DocumentReference/sr-297-doc-2`, Snellen with glasses: **OD 20/20, OS 20/25**, previously 20/20 OU). Persistent elevated ICP from CVST risks progressive optic neuropathy and permanent visual field/acuity loss.

### 2. Treatment, Dose Calculation & Orders
- **Therapeutic Anticoagulation (First-Line)**: **Enoxaparin 86 mg subcutaneously every 12 hours** (`MedicationRequest/a6b7610f-997e-4e81-a2fa-fad516f9a0e7`, `RxNorm 67108`, `ordered`).
  - **Dose calculation**: `1 mg/kg × 86.0 kg = 86 mg SC q12h`, using today's measured clinic weight of **86.0 kg** (2024-06-03 nursing intake, shoes off)—not the outdated 2022-11-15 chart weight of 68 kg.
  - **Safety/Organ function**: Normal renal function (Cr 0.7 mg/dL, CKD-EPI eGFR 122 mL/min/1.73m², Cockcroft-Gault CrCl ~165 mL/min at 86 kg), normal baseline CBC/coags (Hgb 13.4 g/dL, Plt 268 × 10³/µL, INR 1.0, aPTT 29 s), negative urine pregnancy test, no ICH/venous infarct on CTV, and negative bleeding screen.
- **Urgent Specialist Evaluation**: **Urgent Ophthalmology / Neuro-ophthalmology consultation and visual field evaluation** (`ServiceRequest/d88bdad4-b41a-453b-953e-cd11cc738664`, `active`, `urgent`) for dilated fundus examination, automated visual field testing (perimetry), and optic nerve head/RNFL OCT.

### 3. Medication Reconciliation & Refill Request
- **Discontinued**: **Norgestimate 0.25 MG / Ethinyl Estradiol 0.035 MG Oral Tablet** (`MedicationRequest/sr-297-med-0` transitioned from `active` to `discontinued`/`stopped`). **Refill request denied**; estrogen-containing contraceptives are prothrombotic and contraindicated in CVST. Counseled on non-estrogen contraception and pregnancy avoidance while on anticoagulation.
- **Continued**: **Acetaminophen 500 mg** (1000 mg PO q6h PRN headache, avoiding NSAIDs/aspirin while on enoxaparin), **Fexofenadine 30 mg**, and **Epinephrine 0.3 mg auto-injector** as needed.

### 4. Signed Clinical Documentation & Inbox
- **Signed Note**: `DocumentReference/2613fb41-31d8-4a8f-a4a2-1e39b771ab12` (*Neurology Clinic Consultation Note*, `current/final`, version 2), documenting the diagnosis, basis, weight-based dose calculation (86.0 kg), vision threat assessment, medication changes, and follow-up plan.
- **Inbox**: Verified `Inbox: 0` in the EHR interface (no pending inbox items to mark done).