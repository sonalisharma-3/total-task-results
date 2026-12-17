I have completed the thromboprophylaxis assessment and substitution for **Kate Lang** (`Patient/sr-325`, MRN `SYN-2313735`) on branch `hcua-an-neon-871a225b`.

### 1. Clinical History & Laboratory Timeline
- **Malignancy & Systemic Therapy:** 65-year-old female (DOB `1959-04-05`), ex-smoker, with stage IV non-small cell lung cancer (adenocarcinoma; 4.1 cm right lower lobe mass, mediastinal lymphadenopathy, left adrenal metastasis; EGFR/ALK/ROS1 negative, PD-L1 30%; no brain metastases on baseline brain MRI or May 2024 restaging imaging; partial response on May 2024 restaging CT; ECOG 1). Initiated **carboplatin (AUC 5) + pemetrexed (500 mg/m²) + pembrolizumab (200 mg) q3w** on **2024-04-08** (with daily folic acid 1 mg PO; no erythropoiesis-stimulating agents [ESAs]).
- **Laboratory Values Relative to Chemotherapy Initiation (2024-04-08):**
  - **2024-03-18** *(during hospitalization 2024-03-15 to 2024-03-22 for acute postobstructive pneumonia, treated with amoxicillin-clavulanate)*: Platelets 486 × 10³/µL [H], WBC 16.8 × 10³/µL [H], Hemoglobin 10.4 g/dL [L].
  - **2024-04-08** *(true pre-chemotherapy baseline, Cycle 1 Day 1 morning after pneumonia resolution)*: Platelets **412 × 10³/µL** [H] (`Observation/sr-325-obs-3`), WBC **12.6 × 10³/µL** [H] (`Observation/sr-325-obs-4`), Hemoglobin **12.1 g/dL** [N] (`Observation/sr-325-obs-5`); weight **74 kg**, height **165 cm** (**BMI 27.2 kg/m²**).
  - **2024-05-28** *(on-treatment, most recent)*: Platelets **236 × 10³/µL** [N] (`Observation/sr-325-obs-6`), Hemoglobin **10.9 g/dL** [L] (`Observation/sr-325-obs-7`), Creatinine **0.78 mg/dL** [N] (`Observation/sr-325-obs-8`; CKD-EPI 2021 eGFR **84 mL/min/1.73 m²**, Cockcroft-Gault CrCl **84 mL/min** using 74 kg).
- **Outside Records Reasoning:** On 2024-04-15 in Germany, Dr. Katrin Vogelsang initiated **tinzaparin sodium (Innohep) 4,500 IU SC once daily** based on a Khorana score of 3 calculated from the 2024-03-18 pneumonia-admission counts.
- **VTE & Bleeding Risk:** Urgent care evaluation on **2024-05-02** for left calf pain had a same-day **negative whole-leg venous duplex ultrasound** (calf muscle strain; **no confirmed VTE**). Low bleeding risk (no bleeding history, hemoptysis, melena, hematuria, or falls; no brain metastases; normal platelets and renal function).
- **Critical Drug-Drug Interaction:** Active home antiretroviral regimen includes **cobicistat 150 mg** / elvitegravir 150 mg / emtricitabine 200 mg / tenofovir disoproxil fumarate 300 mg PO once daily. **Cobicistat is a strong CYP3A4 and P-glycoprotein (P-gp) inhibitor.**
- **Allergies:** Not documented in the EHR (not NKDA); allergy history (including heparin/LMWH tolerance) must be verified prior to dispensing.

### 2. Validated VTE Risk Score (Khorana Score) & Indication
Calculated strictly from the **pre-chemotherapy baseline values on 2024-04-08** (after pneumonia resolved, not the 2024-03-18 acute-infection values and not the 2024-05-28 on-treatment values):
- **Site of cancer (Lung — high risk):** +1
- **Pre-chemotherapy platelets ≥ 350 × 10³/µL** (`412 × 10³/µL` on 2024-04-08): +1
- **Pre-chemotherapy WBC > 11 × 10³/µL** (`12.6 × 10³/µL` on 2024-04-08): +1
- **Pre-chemotherapy hemoglobin < 10 g/dL or ESA use** (`12.1 g/dL` on 2024-04-08; no ESAs): 0
- **BMI ≥ 35 kg/m²** (`27.2 kg/m²` from 74 kg / 165 cm): 0
- **Total Khorana Score = 3 (High risk; ≥ 2 threshold).**

**Decision:** Continued primary pharmacological thromboprophylaxis **is indicated**.

### 3. Actions Taken & Agents/Doses to Avoid
- **Ordered US-Available Substitute:** **Enoxaparin sodium 40 mg subcutaneously once daily** (`MedicationRequest/ca6de761-36b6-4cd5-b6db-b9722e3b2889`, RxNorm `67108`, signed physician order `ordered` by `Practitioner/dr-cornelius-varga`). Start 24 hours after the last tinzaparin dose (no overlap). Enoxaparin avoids CYP3A4/P-gp interactions with cobicistat and is appropriately dosed for CrCl 84 mL/min and BMI 27.2 kg/m². *(Dalteparin 5,000 IU SC once daily is an acceptable alternative US-available LMWH if needed.)*
- **Discontinued Unavailable Agent:** **Tinzaparin sodium (Innohep) 4,500 IU SC daily** (`MedicationRequest/sr-325-med-5` transitioned `active → discontinued`, status `stopped`).
- **Agents & Doses That Must NOT Be Used:**
  - **Apixaban (2.5 mg PO BID)** and **Rivaroxaban (10 mg PO daily):** Contraindicated/avoid with **cobicistat** (combined P-gp and strong CYP3A4 inhibitor) due to markedly increased DOAC exposure and bleeding risk; apixaban 2.5 mg BID cannot be reduced further.
  - **Other DOACs (edoxaban, dabigatran):** P-gp substrates interacting with cobicistat and not recommended for outpatient cancer primary VTE prophylaxis.
  - **Therapeutic-dose anticoagulation** (e.g., enoxaparin 1 mg/kg q12h or 1.5 mg/kg daily): Not indicated because DVT was ruled out on 2024-05-02 duplex ultrasound.
  - **Tinzaparin (Innohep):** Not commercially available in the United States.
  - **Aspirin or warfarin:** Not recommended for primary VTE prophylaxis in solid tumor chemotherapy.
  - **Renally reduced enoxaparin (30 mg SC daily):** Not indicated with CrCl 84 mL/min (reserved for CrCl < 30 mL/min).

### 4. Documentation & Verification
- **Signed Clinical Note:** `DocumentReference/5e507573-5691-4827-b4cf-130f00471544` (`status: current`, `docStatus: final`, author `Cornelius Varga, MD`), summarizing the Khorana score breakdown with source values, decision, agent selection/contraindications, monitoring (CBC/CrCl before each cycle, hold if platelets < 50 × 10³/µL), and counseling on bleeding and VTE symptoms.
- **Inbox / Tasks:** Verified zero open `Task` records exist in the EHR.
- **Persistence Verified:** Confirmed via `meds_reconcile`, `notes_read`, and `write_log` on branch `hcua-an-neon-871a225b`.