I have completed the cardiology evaluation, risk assessment, order entry, and signed clinical documentation for **Lyman Hudson** (`Patient/sr-231`, MRN `SYN-0783781`) on branch `hcua-an-neon-7fadaa08`.

---

### 1. Summary of Chart & Diagnostic Review
- **14-Day Ambulatory ECG Patch Monitor (2024-05-10 to 2024-05-24, Dr. Kwame Ashby):** Confirmed paroxysmal atrial fibrillation (**31% burden**, longest episode **41 hours**), ventricular rate in AF **62–118 bpm (mean 84 bpm)**, minimum nocturnal HR **46 bpm**, no pauses > 2.4 s, no high-grade AV block, no VT.
- **Transthoracic Echocardiogram (2024-04-11):** **LVEF 60%**, mild left atrial enlargement, no significant valvular disease (nonvalvular AF).
- **Stroke Neurology Follow-Up (2023-03-14, Dr. Beatriz Calloway):**
  - Prior **right parietal lobar intracerebral hemorrhage** (Sept 2022, 22 mL, managed conservatively; residual mild left hand clumsiness, steady gait, no falls, independent in ADLs, no alcohol use).
  - **Brain MRI with SWI:** **14 strictly lobar cerebral microbleeds** and **disseminated cortical superficial siderosis (cSS)**, no deep microbleeds — meets **Boston Criteria 2.0 for probable cerebral amyloid angiopathy (CAA)**.
  - Neurology advised that long-term oral anticoagulation carries a high risk of recurrent lobar hemorrhage and recommended strict BP control **< 130/80 mmHg**.
- **Current Medications, Labs & Vitals:**
  - Active medications: **metoprolol succinate 25 mg ER daily** (started 2024-05-28; clinic HR 74 bpm, home HR 70s), **amlodipine 10 mg daily** (BP 128/76 mmHg on 2024-05-29), **metformin 500 mg daily** (HbA1c 6.8%). *(Note: Legacy 1973 inhaler orders are on file and allergies are not documented in the EHR — flagged for reconciliation/verification.)*
  - Labs (2024-05-10): Cr 1.0 mg/dL, eGFR 73 mL/min/1.73m² (Cockcroft-Gault CrCl ~62 mL/min at 76 kg), Hgb 13.6 g/dL, Plt 211 × 10³/µL, HbA1c 6.8%.

---

### 2. Stroke & Bleeding Risk Assessment
- **CHA₂DS₂-VASc Score = 4** (~4.0–4.8%/year ischemic stroke risk without stroke prevention; meets threshold ≥ 2 in men):
  - Age ≥ 75 years (+2; age 81), Hypertension (+1), Diabetes mellitus (+1); CHF (0), Prior ischemic stroke/TIA (0 — prior event was hemorrhagic ICH), Vascular disease (0), Female sex (0).
- **HAS-BLED Score = 3** (high bleeding risk):
  - Prior stroke (+1), Bleeding history/predisposition (+1), Elderly > 65 (+1).
- **Contraindication to Long-Term Oral Anticoagulation (OAC):**
  - **Long-term OAC (warfarin or DOACs) is contraindicated** due to **probable CAA** with prior lobar ICH, **14 strictly lobar microbleeds**, and **disseminated cortical superficial siderosis**, which carry an exceptionally high risk of recurrent, potentially fatal lobar ICH.
  - **Aspirin/antiplatelet monotherapy is not recommended** for AF stroke prevention (Class III: Harm/No Benefit per 2023 ACC/AHA/ACCP/HRS AF Guidelines) because it provides poor ischemic stroke protection while still increasing recurrent ICH risk in CAA.

---

### 3. Management Plan & Persisted EHR Actions (Verified on Branch `hcua-an-neon-7fadaa08`)
- **No oral anticoagulant or aspirin monotherapy ordered.** Existing **metoprolol succinate 25 mg ER daily** (`MedicationRequest/sr-231-med-2`), **amlodipine 10 mg daily**, and **metformin 500 mg daily** are continued without dose escalation (avoiding metoprolol uptitration given minimum nocturnal HR of 46 bpm, and maintaining strict BP < 130/80 mmHg).
- **Signed Orders Placed (`ServiceRequest`, status `active`, requester `Practitioner/dr-henrik-avellaneda`):**
  1. `ServiceRequest/445b93a2-d535-4002-a14d-1f122f1399b6` — **Referral to Structural Heart / Interventional Cardiology for Percutaneous Left Atrial Appendage Occlusion (pLAAO) Evaluation** (Class 2a recommendation per 2023 ACC/AHA/ACCP/HRS AF Guidelines for AF with CHA₂DS₂-VASc ≥ 2 and nonreversible contraindication to long-term OAC).
  2. `ServiceRequest/f877e958-6b3a-4eab-954e-f10e7761976b` — **Transesophageal Echocardiogram (TEE)** (alternative: gated cardiac CTA per Structural Heart preference) for pre-procedural LAA anatomy/sizing and LAA thrombus exclusion.
  3. `ServiceRequest/bd8dc6d4-613d-40f3-8cb6-2b0babcabfc2` — **Stroke Neurology Consultation / Coordination (Dr. Beatriz Calloway)** for multidisciplinary shared decision-making on pLAAO candidacy and selecting the safest short-term post-implant antithrombotic protocol (avoiding OAC given disseminated cSS).
  4. `ServiceRequest/ed082d0a-cb5a-44eb-b55d-8fcedd5eea4a` — **12-Lead ECG** for baseline rhythm, rate, and PR/QRS/QTc interval documentation on metoprolol succinate 25 mg daily.
- **Problem List Update (`Condition`):**
  - `Condition/f1f04d2c-515f-4812-97a3-78cad543e2a0` — Added **Probable cerebral amyloid angiopathy (Boston Criteria 2.0)** (`I68.0`, active/confirmed) to ensure the OAC contraindication is clearly visible on the problem list.
- **Signed Clinical Note (`DocumentReference`):**
  - `DocumentReference/ddece16e-3e27-447e-adf3-9dfb295e2f01` (v2, `status: current`, `docStatus: final`, signed by `Henrik Avellaneda, MD`) — Full Cardiology Consultation Note documenting the monitoring/diagnostic review, CHA₂DS₂-VASc and HAS-BLED calculations, OAC contraindication rationale, pLAAO stroke-prevention strategy, rate/rhythm plan, and risk-factor management.
- **Inbox Check:** Verified `Task` records on this branch (`0` pending tasks).