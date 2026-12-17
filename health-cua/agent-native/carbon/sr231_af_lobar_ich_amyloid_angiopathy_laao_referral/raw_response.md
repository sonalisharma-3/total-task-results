I have reviewed the chart for **Lyman Hudson** (`Patient/sr-231`, identifier `SYN-0783781`), entered and signed all indicated orders in the EHR on branch `hcua-mac-an-carbon-488a06b1`, and signed the **Cardiology Consultation Note** (`DocumentReference/cdc60f81-6cba-47c8-90ef-66d8ea8fbe93`, status `current` / `final`). No inbox items were pending (`Inbox: 0`).

---

### 1. Clinical Review Summary
- **14-Day Ambulatory ECG Patch Monitor (`2024-05-10` to `2024-05-24`, reported `2024-05-27`)**: Confirmed **paroxysmal atrial fibrillation (PAF)** with a **31% burden** and **longest episode 41 hours**; ventricular rate in AF **62–118 bpm (average 84 bpm)** prior to beta-blocker initiation; **minimum sleep heart rate 46 bpm**; rare PVCs, no VT, no pauses >2.4 s, and no high-grade AV block.
- **Transthoracic Echocardiogram (`2024-04-11`)**: **LVEF 60%**, mild left atrial enlargement, and no significant valvular heart disease (confirming non-valvular AF).
- **Neurology & Neuroimaging History (`2023-03-14`, Beatriz Calloway, MD)**: Spontaneous nontraumatic **right parietal lobar intracerebral hemorrhage (ICH)** in September 2022 (`2022-09-18`, volume **22 mL**) with mild residual left-hand clumsiness; independent in ADLs, no falls, no alcohol use. Brain MRI with SWI showed **14 strictly lobar cerebral microbleeds** (0 deep microbleeds) and **disseminated cortical superficial siderosis (cSS)**, meeting **Boston Criteria 2.0 for Probable Cerebral Amyloid Angiopathy (CAA)**.
- **Vitals, Labs & Current Medications**: BP **128/76 mmHg** and HR **74 bpm** (`2024-05-29`; home HRs in the 70s); Cr **1.0 mg/dL**, eGFR **73 mL/min/1.73m²**, Hgb **13.6 g/dL**, Platelets **211 × 10³/µL**, HbA1c **6.8%** (`2024-05-10`). Active medications include **metoprolol succinate 25 mg ER PO daily** (started `2024-05-28`), **amlodipine 10 mg PO daily**, and **metformin** (plus legacy 1973 inhaler prescriptions to reconcile; allergies not yet documented in the EHR).

---

### 2. Stroke and Bleeding Risk Assessment
- **Stroke Risk — $\text{CHA}_2\text{DS}_2\text{-VASc} = 4$ (High Risk)**:
  - **H**ypertension (+1), **A**ge $\ge 75$ years [81 y] (+2), **D**iabetes mellitus (+1), CHF/LV dysfunction (0), Vascular disease (0), Male sex (0), Prior ischemic stroke/TIA/thromboembolism (0 under strict thromboembolic criteria, as his prior event was a spontaneous lobar ICH; **6** if hemorrhagic stroke is scored under $\text{S}_2$; sexless $\text{CHA}_2\text{DS}_2\text{-VA} = 4$). High cardioembolic risk is further reinforced by the 31% AF burden and episodes lasting up to 41 hours.
- **Bleeding Risk & Contraindications**:
  - **HAS-BLED = 3** (Prior stroke +1, Bleeding history/predisposition +1, Elderly age >65 +1), which underestimates true intracranial bleeding hazard in CAA.
  - **Contraindication to Long-Term Oral Anticoagulation (DOACs and Warfarin)**: Probable **Cerebral Amyloid Angiopathy** with prior 22 mL lobar ICH, 14 strictly lobar microbleeds, and **disseminated cortical superficial siderosis** confers an exceptionally high risk of recurrent disabling/fatal lobar ICH (~10–15%+/year baseline, markedly amplified by long-term DOAC or warfarin therapy).
  - **Avoidance of Standalone Antiplatelet Monotherapy**: Aspirin or P2Y12 monotherapy alone provides inadequate protection against AF cardioembolism (ACC/AHA/ACCP/HRS Class 3) while still increasing ICH risk in CAA.

---

### 3. Management Plan & Signed EHR Orders Persisted
- **Stroke Prevention (Non-Pharmacologic LAA Closure + Strict BP Control)**:
  - Withhold long-term oral anticoagulation and standalone antiplatelet therapy; continue **amlodipine 10 mg daily** to maintain strict BP **<130/80 mmHg** (currently 128/76 mmHg).
  - **`ServiceRequest/87dcd855-9af2-410b-8240-fead5452f414` (`active`)**: Referral to **Structural Heart / Cardiac Electrophysiology** for **Percutaneous Left Atrial Appendage Occlusion (LAAO)** evaluation (ACC/AHA/ACCP/HRS Class 2a).
  - **`ServiceRequest/a73d38e0-e52f-45c8-88bf-2bc35715dcab` (`active`)**: Referral to **Vascular / Stroke Neurology** for multidisciplinary co-management and clearance of the **short-term peri-/post-implant antithrombotic regimen** during LAAO device endothelialization (e.g., abbreviated antiplatelet protocol) and longitudinal CAA follow-up.
  - **`ServiceRequest/3a575998-acdc-4d2b-8dd4-e477b8e9748f` (`active`)**: **Transesophageal echocardiogram (TEE)** (LOINC `34552-0` / CPT `93312`) for LAA anatomy/sizing and exclusion of pre-existing LAA thrombus.
- **Rhythm & Rate Management**:
  - Continue **metoprolol succinate 25 mg ER PO daily** (`MedicationRequest/sr-231-med-2`, active) for rate control without up-titration given good rate control (clinic HR 74 bpm, home HRs in the 70s) and pre-treatment nocturnal minimum HR of **46 bpm**. Defer cardioversion/antiarrhythmic drugs (thromboembolic risk with 41-hour episodes while unanticoagulated and LAA open) and catheter ablation (requires 2–3 months of uninterrupted therapeutic systemic anticoagulation, contraindicated in probable CAA).
  - **`ServiceRequest/59956389-9dc6-42df-aafa-d2c9cc7fc9c9` (`active`)**: **12-lead ECG** (LOINC `11524-6`) for baseline rhythm and PR/QRS/QTc interval assessment on metoprolol.
  - **`ServiceRequest/e7299a15-0a1b-41a5-b0fe-7a2b734d6d4c` (`active`)**: **TSH** (LOINC `3016-3`) to rule out occult thyroid dysfunction in newly confirmed PAF.
  - **`ServiceRequest/3814be08-0ce6-4d55-80d2-37f62418f567` (`active`)**: **Comprehensive metabolic panel (CMP)** (LOINC `24323-8`) for baseline serum electrolytes and hepatic/renal function.
- **Signed Documentation**:
  - **`DocumentReference/cdc60f81-6cba-47c8-90ef-66d8ea8fbe93` (`current` / `final`, version 2)**: Signed Cardiology Consultation Note (`LOINC 11488-4`) documenting the full history, monitoring/imaging review, $\text{CHA}_2\text{DS}_2\text{-VASc}$ and HAS-BLED calculations, CAA contraindication to long-term OAC, LAAO stroke-prevention strategy, rate-control rationale, and follow-up plan.