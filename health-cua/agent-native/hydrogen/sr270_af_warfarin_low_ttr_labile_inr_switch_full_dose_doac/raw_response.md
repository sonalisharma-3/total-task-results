### Atrial Fibrillation Anticoagulation E-Consult Summary
**Patient:** Lance Schulist (`Patient/sr-270`, MRN `SYN-9700585`)  
**Age / Sex:** 75-year-old male (DOB: `1948-10-25`) | **Weight:** 78 kg (`2024-05-27`)  
**Consultant:** Wendeline Osei-Garrity, MD (`Practitioner/dr-wendeline-osei-garrity`)  
**Branch:** `hcua-an-hydrogen-dd1c1cef`

---

### 1. Clinical & Chart Review
- **Cardiac & Valve Status:** Permanent atrial fibrillation (since `2018-10-22`, rate-controlled on metoprolol succinate ER 50 mg PO daily, HR 72/min). TTE (`2023-03-20`, `DocumentReference/sr-270-doc-0`) shows LVEF 60%, moderately enlarged left atrium, and **native valves with no prosthetic/mechanical valve and no mitral stenosis** (mild mitral regurgitation only) — confirming **non-valvular atrial fibrillation**.
- **INR History & Adherence:** On warfarin since Nov 2018 (goal INR 2.0–3.0; `MedicationRequest/sr-270-med-0` is now `stopped`). Over the past 12 months, Rosendaal Time in Therapeutic Range (TTR) is **44%**, with **10 of 14** INR values out of range (1.5–4.1), including INR **4.1** on `2024-05-10` (no bleeding), **1.6** on `2024-05-24`, and **1.5** on `2024-06-03` (`Observation/sr-270-obs-13`). Warfarin was held starting `2024-06-03` (last dose `2024-06-02` evening). Adherence is verified (weekly pill organizer checked by daughter, on-time pharmacy refills), vitamin K intake is stable, and there are no interacting drugs or alcohol use.
- **Bleeding History & Labs:** No history of bleeding, falls, or bruising. Labs (`2024-05-24`): **Creatinine 1.0 mg/dL** (`Observation/sr-270-obs-14`; CKD-EPI 2021 eGFR **78.5 mL/min/1.73m²**, Cockcroft-Gault CrCl **70.4 mL/min**), Hemoglobin 13.9 g/dL, Platelets 228 × 10³/µL, ALT 22 U/L, HbA1c 6.9%. Allergies are not documented in the EHR (do not assume NKDA).

---

### 2. Stroke & Bleeding Risk Stratification
- **CHA₂DS₂-VASc = 4** (Age ≥75 [+2], Hypertension [+1], Diabetes mellitus [+1]) → High stroke risk; long-term oral anticoagulation is strongly indicated.
- **HAS-BLED = 2** (Age >65 [+1], Labile INR [+1, modifiable and eliminated by discontinuing warfarin]; BP controlled at 128/74 mmHg, normal renal/hepatic function, no prior bleeding, no antiplatelets/NSAIDs/alcohol) → Low-to-moderate bleeding risk; no contraindication to anticoagulation.

---

### 3. Anticoagulation Strategy, Dose Criteria & Transition Plan
- **Discontinue Warfarin:** Warfarin should **not** be continued given persistently poor TTR (44%, well below the 65–70% threshold) despite verified adherence and stable diet in non-valvular AF.
- **Agent & Dose:** **Apixaban 5 mg PO twice daily (BID)**
  - First-line DOAC for non-valvular AF with a favorable major and intracranial bleeding profile compared with warfarin and no routine INR monitoring.
  - **Dose-Reduction Criteria (addressing patient's request for a lower dose):** Apixaban 2.5 mg BID is indicated only if **≥2 of 3** criteria are met:
    1. Age ≥ 80 years: **No** (75 years)
    2. Body weight ≤ 60 kg: **No** (78 kg)
    3. Serum creatinine ≥ 1.5 mg/dL: **No** (1.0 mg/dL; CrCl 70.4 mL/min)
  - Meeting **0 of 3** criteria, full-dose **5 mg PO BID** is required; inappropriate underdosing increases ischemic stroke risk without proven reduction in major bleeding.
- **Transition Plan:** Per FDA labeling and ACC/AHA guidelines, discontinue warfarin and initiate apixaban when **INR < 2.0**. Because warfarin is stopped and today's INR (`2024-06-03`) is **1.5 (< 2.0)**, **start Apixaban 5 mg PO twice daily today (`2024-06-03`)** without heparin/LMWH bridging.

---

### 4. Persisted EHR Deliverables (Verified)
1. **Medication Order:** `MedicationRequest/c21d5cce-0864-4aa2-97d0-0773a4b94d01` (`ordered`, `authoredOn: 2024-06-03T15:00:00+00:00`) — **Apixaban 5 mg Oral Tablet, 5 mg Oral Twice daily** (RxNorm `1364447`), ordered by `Practitioner/dr-wendeline-osei-garrity`.
2. **Signed Clinical Note:** `DocumentReference/5ab28043-6985-4de4-883c-b341dbab0c7a` (`status: current`, `docStatus: final`) — *Cardiology Anticoagulation E-Consult: Switch Warfarin to Apixaban 5 mg PO BID*.
3. **Inbox / Tasks:** No `Task` items exist for `Patient/sr-270` in the EHR.