### Clinical Assessment & Thromboprophylaxis Substitution — `Patient/sr-325` (Kate Lang, MRN `SYN-2313735`)

#### 1. Review of Clinical History
- **Cancer & Treatment**: 65-year-old female (ex-smoker; weight 74 kg, height 165 cm, BMI 27.2 kg/m²) with **stage IV non-small cell lung cancer (adenocarcinoma)** (`Condition/sr-325-cond-0`; 4.1 cm RLL mass, mediastinal nodes, left adrenal metastasis; EGFR/ALK/ROS1 negative, PD-L1 30%; no brain metastases on initial or restaging MRI).
  - Prior RLL postobstructive pneumonia (`Condition/sr-325-cond-1`, hospitalized 2024-03-15 to 2024-03-22 in Germany, treated with amoxicillin-clavulanate) resolved prior to chemotherapy.
  - Started **Cycle 1 Day 1 on 2024-04-08**: carboplatin AUC 5 (560 mg IV q3w), pemetrexed 500 mg/m² (900 mg IV q3w), and pembrolizumab (200 mg IV q3w), with daily folic acid 1 mg PO; no erythropoiesis-stimulating agents (ESAs). Restaging CT (2024-05-29) showed partial response; ECOG 1.
- **Laboratory Timeline Relative to Chemotherapy Start (2024-04-08)**:
  - **2024-03-18 (Day -21, during acute postobstructive pneumonia)**: Platelets 486 × 10³/µL [H] (`Observation/sr-325-obs-0`), Leukocytes 16.8 × 10³/µL [H] (`Observation/sr-325-obs-1`), Hemoglobin 10.4 g/dL [L] (`Observation/sr-325-obs-2`).
  - **2024-04-08 (Day 0, true pre-chemotherapy baseline after pneumonia resolution)**: Platelets 412 × 10³/µL [H] (`Observation/sr-325-obs-3`), Leukocytes 12.6 × 10³/µL [H] (`Observation/sr-325-obs-4`), Hemoglobin 12.1 g/dL [N] (`Observation/sr-325-obs-5`).
  - **2024-05-28 (Day +50, most recent labs)**: Platelets 236 × 10³/µL [N] (`Observation/sr-325-obs-6`), Hemoglobin 10.9 g/dL [L] (`Observation/sr-325-obs-7`), Creatinine 0.78 mg/dL [N] (`Observation/sr-325-obs-8`; eGFR 84 mL/min/1.73m² CKD-EPI 2021, CrCl 84 mL/min Cockcroft-Gault at 74 kg).
- **Outside Prophylaxis Reasoning**: On 2024-04-15 (`DocumentReference/sr-325-doc-2`), Dr. Katrin Vogelsang initiated **tinzaparin sodium (Innohep) 4,500 IU SC daily** (`MedicationRequest/sr-325-med-5`) based on a Khorana score of 3 (calculated from the 2024-03-18 labs during pneumonia) and intact renal function (Cr 0.74 mg/dL).
- **VTE, Bleeding Risk, & Interacting Medications**:
  - **VTE**: Urgent care visit on 2024-05-02 for left calf pain (`DocumentReference/sr-325-doc-3`) had a same-day whole-leg venous duplex ultrasound that **ruled out DVT and superficial vein thrombosis** (diagnosed as left calf muscle strain). No confirmed VTE.
  - **Bleeding risk**: No active bleeding, hemoptysis, melena, hematochezia, hematuria, or falls; no brain metastases; platelets 236 × 10³/µL; intact renal function (CrCl 84 mL/min).
  - **Interacting medications**: **Cobicistat 150 mg / elvitegravir 150 mg / emtricitabine 200 mg / tenofovir disoproxil fumarate 300 mg** (Stribild) daily (`DocumentReference/sr-325-doc-0`, `-doc-1`, `-doc-4`); lisinopril 10 mg daily. **Cobicistat is a strong dual CYP3A4 and P-gp inhibitor.** Allergies are not documented in the EHR (do not assume NKDA).

---

#### 2. Khorana VTE Risk Score & Indication
Calculated from the **true pre-chemotherapy baseline labs on 2024-04-08** (after pneumonia resolution, rather than 2024-03-18 acute infection labs or 2024-05-28 mid-chemotherapy counts):
1. **Cancer site**: Lung (high-risk site) = **+1** (`Condition/sr-325-cond-0`)
2. **Pre-chemotherapy platelets ≥ 350 × 10³/µL**: 412 × 10³/µL on 2024-04-08 (`Observation/sr-325-obs-3`) = **+1**
3. **Pre-chemotherapy hemoglobin < 10 g/dL or ESA use**: 12.1 g/dL on 2024-04-08 (`Observation/sr-325-obs-5`), no ESA = **0**
4. **Pre-chemotherapy leukocytes > 11 × 10³/µL**: 12.6 × 10³/µL on 2024-04-08 (`Observation/sr-325-obs-4`) = **+1**
5. **BMI ≥ 35 kg/m²**: 27.2 kg/m² (74 kg, 165 cm; `Observation/sr-325-obs-9`, `-10`) = **0**
- **Total Khorana Score = 3** (High Risk, threshold ≥ 2).
- **Decision**: **Continued primary pharmacological thromboprophylaxis IS indicated** during outpatient systemic chemotherapy.

---

#### 3. Actions Taken & Agents/Doses to Avoid
- **Ordered Substitute (`MedicationRequest/ded002b4-7e64-4fff-95e1-225262c6a06f`, lifecycle: `ordered`)**:
  - **Enoxaparin sodium 40 mg/0.4 mL subcutaneous prefilled syringe — 40 mg subcutaneously once daily** for primary VTE prophylaxis during outpatient chemotherapy (US-available LMWH; no CYP3A4/P-gp interaction with cobicistat; appropriate for CrCl 84 mL/min).
- **Discontinued Outside Agent (`MedicationRequest/sr-325-med-5`, transitioned `active → stopped`)**:
  - **Tinzaparin sodium (Innohep) 4,500 IU prefilled syringe** discontinued (unavailable in the United States).
- **Agents/Doses That Should NOT Be Used**:
  - **Tinzaparin**: Discontinued/unavailable in the US.
  - **Apixaban (2.5 mg PO BID) and Rivaroxaban (10 mg PO daily)**: **Avoid/contraindicated** due to concomitant **cobicistat** (strong dual CYP3A4 and P-gp inhibitor), which markedly increases DOAC exposure and bleeding risk.
  - **Therapeutic-dose anticoagulation** (e.g., enoxaparin 1 mg/kg q12h or 1.5 mg/kg daily): Not indicated because DVT was ruled out on 2024-05-02 venous duplex.
  - **Warfarin**: Not recommended for primary outpatient cancer VTE prophylaxis.

---

#### 4. Documentation & Verification
- **Signed Consultation Note**: `DocumentReference/45ccf328-535b-432e-89dc-46fdcf5a4c31` (`status: current`, `docStatus: final`, authored by Cornelius Varga, MD, `2024-06-03T15:00:00+00:00`), summarizing the clinical history, lab timeline, Khorana score (3), substitution rationale, agents/doses to avoid, and patient counseling on bleeding precautions, VTE symptoms, subcutaneous injection technique, NSAID/aspirin avoidance, and allergy verification at intake.
- **Inbox/Task Check**: No `Task` records exist in the EHR for this patient/branch (`record_query` returned 0 tasks). All persisted records were verified on branch `hcua-an-hydrogen-c81d3a5d`.