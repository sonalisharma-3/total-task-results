### Summary of Cardiology Evaluation — Patient/sr-231 (Lyman Hudson, MRN `SYN-0783781`)

#### 1. Chart & Diagnostics Review
- **14-Day Ambulatory ECG Patch Monitor (2024-05-10 to 2024-05-24, `DocumentReference/sr-231-doc-1`)**: Paroxysmal atrial fibrillation (31% burden, longest episode 41 hours, ventricular rate 62–118 bpm, average 84 bpm). Minimum nocturnal HR 46 bpm; no pauses > 2.4 s, no high-grade AV block, no VT.
- **Transthoracic Echocardiogram (2024-04-11, per `DocumentReference/sr-231-doc-2`)**: LVEF 60%, mild left atrial enlargement, no significant valvular disease.
- **Neurology Stroke Clinic Follow-Up (2023-03-14, Dr. Beatriz Calloway, `DocumentReference/sr-231-doc-0`)**: History of right parietal lobar intracerebral hemorrhage (ICH) in September 2022 (22 mL, managed conservatively), with residual mild left hand clumsiness. Brain MRI (SWI) showed **14 strictly lobar cerebral microbleeds and disseminated cortical superficial siderosis** (no deep microbleeds), meeting **Boston Criteria 2.0 for probable cerebral amyloid angiopathy (CAA)**. Neurology explicitly noted that long-term oral anticoagulation carries a high risk of recurrent lobar hemorrhage.
- **Medications & Labs**: Metoprolol succinate 25 mg ER daily (started 2024-05-28; HR 74 bpm, BP 128/76 mmHg), amlodipine 10 mg daily, metformin 500 mg daily (plus albuterol and fluticasone/salmeterol inhalers). Labs (2024-05-10): Cr 1.0 mg/dL, eGFR 73 mL/min/1.73m² (Cockcroft-Gault CrCl ~62 mL/min at 76 kg), Hgb 13.6 g/dL, Plt 211 × 10³/µL, HbA1c 6.8%. Allergies are not documented in the chart.

#### 2. Stroke & Bleeding Risk Assessment
- **CHA₂DS₂-VASc = 4** (Hypertension +1, Age ≥ 75 +2 [age 81], Diabetes mellitus +1; male sex 0, no CHF 0, no prior ischemic stroke/TIA 0, no vascular disease 0) → High annual ischemic stroke risk (~4.0–4.8%/year without anticoagulation).
- **HAS-BLED = 2** (Bleeding history/predisposition +1, Age > 65 +1) **plus absolute/strong contraindication to systemic oral anticoagulation**: Probable CAA with prior lobar ICH and disseminated cortical superficial siderosis carries an unacceptably high risk of recurrent, potentially fatal lobar ICH on warfarin or DOACs. Empiric antiplatelet therapy (e.g., aspirin) is ineffective for AF stroke prevention and also increases ICH risk in CAA.

#### 3. Management Plan & Signed Orders Placed (`hcua-mac-an-hydrogen-3756385e`)
- **Stroke Prevention**:
  - Avoid long-term oral anticoagulation and avoid empiric antiplatelet therapy.
  - **`ServiceRequest/b1e0286b-11f7-40b6-b1b6-40ac09c6366a`**: *Referral to Structural Heart / Interventional Cardiology for Left Atrial Appendage Occlusion (LAAO) evaluation* (ACC/AHA/HRS Class 2a indication for AF with CHA₂DS₂-VASc ≥ 2 and nonreversible contraindication to long-term OAC), including pre-procedural LAA imaging (TEE or cardiac CTA).
  - **`ServiceRequest/c978f8c6-1668-477f-ba62-56cd77a6ba41`**: *Consultation to Stroke Neurology for LAAO peri-procedural antithrombotic co-management* (multidisciplinary planning of the safest short-term peri-procedural regimen given probable CAA).
- **Rate & Rhythm / Workup**:
  - Continue metoprolol succinate 25 mg ER daily (rate controlled at 74 bpm; avoid uptitration given prior nocturnal min HR 46 bpm). Continue amlodipine 10 mg daily (target BP < 130/80 mmHg) and metformin 500 mg daily.
  - **`ServiceRequest/ef7b56cf-c5b4-48bb-b7bd-eec3408043dd`**: *12-lead ECG* (`11524-6`) — baseline clinic ECG.
  - **`ServiceRequest/7cd12240-a027-4ad7-806d-b91a66c4a38d`**: *TSH* (`3016-3`) — screen for thyroid dysfunction.
  - **`ServiceRequest/93cbb63b-372f-4a31-94c1-eba0d9564780`**: *Comprehensive metabolic panel (CMP)* (`24323-8`) — baseline electrolytes, renal, and hepatic function.

#### 4. Clinical Documentation
- Signed Cardiology Consultation Note in the EHR: **`DocumentReference/cae6740f-0631-4bb3-b489-d5637adcaac7`** (`status: current/final`, version 2), titled *"Cardiology Consultation - Atrial Fibrillation Stroke Prevention"*.
- Checked EHR Inbox (`0` pending items).