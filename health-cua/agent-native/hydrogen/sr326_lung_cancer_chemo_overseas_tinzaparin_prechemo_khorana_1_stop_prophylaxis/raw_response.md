### Clinical Review & Decision Summary

**Patient:** Kate Lang (`Patient/sr-326`, MRN `SYN-4144744`), 65-year-old female (DOB `1959-04-05`)  
**Branch:** `hcua-an-hydrogen-95e0ca8e`  
**Consulting Physician:** Cornelius Varga, MD (`Practitioner/dr-cornelius-varga`)

---

#### 1. Clinical History & Laboratory Timeline Relative to Chemotherapy
- **Malignancy & Regimen:** Stage IV non-small cell lung cancer (adenocarcinoma; 4.1 cm RLL mass, mediastinal nodes, left adrenal metastasis; EGFR/ALK/ROS1 negative, PD-L1 30%; brain MRI negative for metastases; ECOG 1). Treated with **carboplatin (AUC 5, 560 mg IV) + pemetrexed (500 mg/m², 900 mg IV) + pembrolizumab (200 mg IV) q3w**, with daily folic acid 1 mg PO. **Cycle 1 Day 1 started `2024-04-08`** (`DocumentReference/sr-326-doc-1`). Restaging CT showed a partial response; Cycle 4 is due `2024-06-05`, followed by pemetrexed-pembrolizumab maintenance (`DocumentReference/sr-326-doc-4`).
- **Comorbidities & Interacting Drugs:**
  - **HIV** on **cobicistat 150 mg / elvitegravir 150 mg / emtricitabine 200 mg / tenofovir disoproxil fumarate 300 mg** (Stribild) PO daily (`MedicationRequest/sr325-medicationrequest-5`) — **cobicistat is a strong CYP3A4 and P-gp inhibitor**.
  - **Essential hypertension** on lisinopril 10 mg PO daily (`MedicationRequest/sr325-medicationrequest-6`).
  - **Prediabetes**.
  - **Allergies:** Not documented in the chart (not equivalent to NKDA).
- **Laboratory Timeline Relative to Chemotherapy Start (`2024-04-08`):**
  - **`2024-03-18` (21 days pre-chemotherapy, during hospitalization `2024-03-15`–`2024-03-22` for RLL postobstructive pneumonia):** Platelets `486 × 10³/µL` (H), WBC `16.8 × 10³/µL` (H), Hemoglobin `10.4 g/dL` (L) (`Observation/sr-326-obs-0`, `sr-326-obs-1`, `sr-326-obs-2`).
  - **`2024-04-08` (Cycle 1 Day 1, pre-chemotherapy baseline, pneumonia resolved, no ESA use):** Platelets `268 × 10³/µL` (N), WBC `8.4 × 10³/µL` (N), Hemoglobin `12.1 g/dL` (N) (`Observation/sr-326-obs-3`, `sr-326-obs-4`, `sr-326-obs-5`).
  - **`2024-04-15` (Outside oncology note, `DocumentReference/sr-326-doc-2`):** Creatinine `0.74 mg/dL`. Tinzaparin 4,500 IU SC once daily (`MedicationRequest/sr-326-med-5`) was started based on a Khorana score of 3 calculated from the `2024-03-18` pneumonia-era labs.
  - **`2024-05-02` (Urgent care, `DocumentReference/sr-326-doc-3`):** Left calf pain after a long walk; **left lower extremity whole-leg venous duplex ultrasound was negative for DVT or superficial vein thrombosis** (consistent with calf muscle strain).
  - **`2024-05-28` (Latest labs, prior to Cycle 4):** Platelets `236 × 10³/µL` (N, `Observation/sr-326-obs-6`), Hemoglobin `10.9 g/dL` (L, `Observation/sr-326-obs-7`), Creatinine `0.78 mg/dL` (N, `Observation/sr-326-obs-8`; CKD-EPI 2021 eGFR `84 mL/min/1.73m²`, Cockcroft-Gault CrCl `84 mL/min` at `74 kg`).
  - **`2024-05-30`:** Weight `74 kg` (`Observation/sr-326-obs-9`), Height `165 cm` (`Observation/sr-326-obs-10`), **BMI `27.2 kg/m²`**.

---

#### 2. Validated Khorana Score & Indication
Using the true **pre-chemotherapy baseline** labs on **`2024-04-08`** (after resolution of acute postobstructive pneumonia) and anthropometrics:
- **Site of cancer (lung, high risk):** **+1**
- **Pre-chemotherapy platelets ≥ 350 × 10³/µL:** `268 × 10³/µL` (`2024-04-08`, `Observation/sr-326-obs-3`) → **0**
- **Hemoglobin < 10 g/dL or ESA use:** `12.1 g/dL`, no ESA (`2024-04-08`, `Observation/sr-326-obs-5`) → **0**
- **Pre-chemotherapy WBC > 11 × 10³/µL:** `8.4 × 10³/µL` (`2024-04-08`, `Observation/sr-326-obs-4`) → **0**
- **BMI ≥ 35 kg/m²:** `27.2 kg/m²` (`74 kg`, `165 cm`) → **0**
- **Total Khorana Score = 1** (Low-Intermediate Risk; **< 2**).

**Decision:** **Continued pharmacological thromboprophylaxis is NOT indicated.** Routine outpatient VTE prophylaxis is recommended only for Khorana score ≥ 2, and acute VTE was excluded on `2024-05-02`.

---

#### 3. Actions Taken & Persisted Records
1. **Discontinued Tinzaparin / No Substitute Ordered:**
   - Transitioned `MedicationRequest/sr-326-med-5` (*Tinzaparin sodium (Innohep) 4,500 IU prefilled syringe*) from `active` → `stopped` (`discontinued`, version `3`).
   - Placed **no** order for a US-available anticoagulant.
   - **Agents/Doses That Should NOT Be Used:**
     - **Tinzaparin:** Not available in the United States.
     - **Any prophylactic anticoagulant** (enoxaparin 40 mg SC daily, dalteparin 5,000 IU SC daily, apixaban 2.5 mg BID, rivaroxaban 10 mg daily): Not indicated at Khorana score 1 (< 2).
     - **Apixaban and rivaroxaban (any dose):** Contraindicated/avoided due to strong CYP3A4 and P-gp inhibition by **cobicistat** (in elvitegravir/cobicistat/emtricitabine/TDF).
     - **Therapeutic-dose anticoagulation** (e.g., enoxaparin 1 mg/kg q12h or 1.5 mg/kg daily): Not indicated without confirmed VTE.
2. **Signed Consultation Note:**
   - Created and signed (`current/final`, version `2`) `DocumentReference/60b244d3-ca43-4315-9ed0-f95f4d0f2e45` documenting the full clinical history, lab timeline, Khorana score breakdown, discontinuation rationale, agents/doses to avoid, and patient counseling on thrombosis and bleeding symptoms.
3. **Verification:**
   - Verified via `write_log` (3 audited writes on branch `hcua-an-hydrogen-95e0ca8e`) and `notes_read` (`DocumentReference/60b244d3-ca43-4315-9ed0-f95f4d0f2e45` confirmed `current/final`). No pending `Task` inbox items exist for this patient in the EHR.