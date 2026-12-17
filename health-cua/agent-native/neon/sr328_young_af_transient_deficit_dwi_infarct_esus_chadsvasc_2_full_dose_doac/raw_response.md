I have completed the clinical evaluation, risk stratification, treatment orders, and signed cardiology documentation for **Patient/sr-328** (Drew Blanda, MRN `SYN-7054527`) on branch `hcua-v2-an-neon-326c7cd2`.

---

### 1. Clinical Data Summary
- **Demographics & Vitals:** 46-year-old male (DOB `1978-02-25`); BP `122/76 mmHg` (home BP `116–126/70–80 mmHg`, no HTN diagnosis/treatment), HR `72 /min`, weight `86 kg`, height `180 cm` (BMI `26.5 kg/m²`). Allergies are **not documented** in the EHR (not confirmed NKDA; verify before dispensing).
- **Recent Neurological Event:** Presented `2024-05-09` with 40 minutes of right hand numbness/clumsiness and word-finding difficulty (NIHSS 0 on arrival; initially suspected TIA; head CT normal). **Brain MRI with DWI (`2024-05-10`)** confirmed a **9 mm acute infarct in the left precentral cortex (embolic pattern)** with normal MRA head/neck. Neurology diagnosed **acute ischemic stroke with transient deficits (initially ESUS)** and discharged him on aspirin 81 mg daily and atorvastatin 80 mg daily with a 14-day ECG monitor.
- **14-Day Ambulatory ECG Monitor (`2024-05-14` to `2024-05-28`, reported `2024-05-31`):** Underlying sinus rhythm with **paroxysmal atrial fibrillation (total burden 4%, 7 episodes, longest 2 hours 50 minutes, ventricular rates 96–148 bpm)** correlating with patient-triggered palpitations; no VT, no pre-excitation, no pauses >3 s. This reclassifies his prior ESUS as a **cardioembolic ischemic stroke secondary to paroxysmal AF**.
- **Prior Cardiac Testing & Labs:**
  - **TTE with agitated saline (`2024-05-10`):** Normal LV size/function (LVEF 60%), normal LA size, no thrombus, negative bubble study.
  - **12-lead ECG (`2024-05-09`):** Sinus rhythm at 78 bpm.
  - **Labs:** Serum creatinine `0.94 mg/dL` (`2024-05-31`) → **CKD-EPI 2021 eGFR 101 mL/min/1.73 m²**, **Cockcroft-Gault CrCl 119 mL/min** (actual weight 86 kg). Prior labs (`2024-05-09`): TSH `1.6 mIU/L`, Hgb `15.1 g/dL`, platelets `238 × 10³/µL`, HbA1c `5.2%`, LDL `112 mg/dL`. **Missing:** hepatic function tests (LFTs), discrete serum electrolytes, and baseline coagulation screen (INR).

---

### 2. Stroke & Bleeding Risk Stratification
- **CHA₂DS₂-VASc Score (confirmed diagnoses only) = 2:**
  - **C** (CHF/LV dysfunction): **0** (LVEF 60%)
  - **H** (Hypertension): **0** (never diagnosed/treated; normotensive)
  - **A₂** (Age ≥75): **0** (age 46)
  - **D** (Diabetes): **0** (HbA1c 5.2%)
  - **S₂** (Stroke/TIA/thromboembolism): **+2** (confirmed acute ischemic stroke `2024-05-10`, `Condition/sr-328-cond-2`)
  - **V** (Vascular disease): **0** (no CAD/PAD/aortic plaque)
  - **A** (Age 65–74): **0**
  - **Sc** (Female sex): **0** (male)
  - **Interpretation:** Male with CHA₂DS₂-VASc = 2 (and secondary stroke prevention after confirmed cardioembolic ischemic stroke) → **Class I indication for oral anticoagulation**.
- **HAS-BLED Score = 2 currently (modifiable to 1):**
  - Prior stroke (**+1**), concomitant antiplatelet/NSAID drugs (**+1**: aspirin 81 mg daily + naproxen 500 mg PRN). Alcohol (3–4 drinks/wk), renal function, blood pressure, age, and bleeding history are all **0**.
  - Discontinuing aspirin and naproxen reduces HAS-BLED to **1** (low bleeding risk).

---

### 3. Persisted EHR Orders & Signed Clinical Note (Verified)
- **Antithrombotic & Medication Orders:**
  - **Initiated:** `MedicationRequest/d222d473-a007-4fa4-a6fa-0e0058864164` — **Apixaban 5 mg PO twice daily** (`ordered` → `pending-verification`, version 2). Full standard dose (meets 0/3 dose-reduction criteria: age 46 <80, weight 86 kg >60, Cr 0.94 mg/dL <1.5; CrCl 119 mL/min, also avoiding edoxaban's reduced efficacy at CrCl >95 mL/min); safe to initiate 24 days post small 9 mm cortical infarct with NIHSS 0.
  - **Discontinued:** `MedicationRequest/sr-328-med-1` — **Aspirin 81 mg PO daily** (`active` → `discontinued`, version 3) — no CAD/ACS/stent indication; avoids excess bleeding on DOAC.
  - **Discontinued:** `MedicationRequest/sr-328-med-0` — **Naproxen 500 mg PO PRN** (`active` → `discontinued`, version 3) — avoids NSAID + DOAC bleeding risk; documented transition to non-NSAID, non-triptan migraine options (e.g., acetaminophen; avoid triptans due to prior stroke) with neurology coordination.
  - **Continued:** `MedicationRequest/sr-328-med-2` — **Atorvastatin 80 mg PO daily** (`active`).
- **Diagnostic Lab Orders (Missing Studies Only; No Redundant TTE/ECG/TSH/CBC):**
  - **Ordered:** `ServiceRequest/493eae69-ec3d-4384-821f-3c42bb78d0b2` — **Comprehensive metabolic panel (CMP) (`LOINC 24323-8`)** (`active`, version 1) for baseline hepatic function tests (AST, ALT, ALP, bilirubin, albumin) and discrete electrolytes.
  - **Ordered:** `ServiceRequest/4aa8620c-c12d-4650-a122-6c2aac3a688f` — **INR (`LOINC 6301-6`)** (`active`, version 1) for baseline coagulation screening prior to anticoagulation.
- **Signed Clinical Documentation:**
  - `DocumentReference/4e245a6c-0631-475b-8156-dac0fccec4a6` — *"Cardiology Clinic Assessment and Plan: New-Onset Paroxysmal Atrial Fibrillation"* (`status: "current"`, `docStatus: "final"`, version 2).
- **Inbox Check:** Verified `Inbox: 0` in the EHR workstation (no pending inbox items to close).