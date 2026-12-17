### Summary of Clinical Evaluation & Actions Taken

**Patient:** Kate Lang (`Patient/sr-326`, MRN `SYN-4144744`, DOB 1959-04-05, 65-year-old female)  
**Practitioner:** Cornelius Varga, MD (`Practitioner/dr-cornelius-varga`), Hematology and Thrombosis Clinic  
**Date:** 2024-06-03  
**Branch:** `hcua-an-neon-489e52aa`

---

### 1. Clinical History & Laboratory Timeline

- **Malignancy & Systemic Therapy:** Stage IV non-small cell lung cancer (NSCLC), adenocarcinoma (4.1 cm right lower lobe mass, mediastinal lymphadenopathy, left adrenal metastasis; EGFR/ALK/ROS1 negative, PD-L1 30%; no brain metastases on MRI or restaging CT). Started **Cycle 1 Day 1 on 2024-04-08** with carboplatin AUC 5 + pemetrexed 500 mg/m² + pembrolizumab 200 mg IV q3w (plus folic acid 1 mg PO daily). Restaging CT showed partial response; Cycle 4 is due 2024-06-05, followed by pemetrexed-pembrolizumab maintenance (ECOG 1).
- **Pre-Chemotherapy Intercurrent Illness:** Admitted 2024-03-15 to 2024-03-22 for right lower lobe **postobstructive pneumonia**, treated with amoxicillin-clavulanate; completely resolved before chemotherapy started on 2024-04-08.
- **Laboratory Timeline Relative to Chemotherapy Start (2024-04-08):**
  - **2024-03-18** *(during acute postobstructive pneumonia, 3 weeks before chemo)*: Platelets **486 × 10³/µL** [H] (`Observation/sr-326-obs-0`), WBC **16.8 × 10³/µL** [H] (`Observation/sr-326-obs-1`), Hemoglobin **10.4 g/dL** [L] (`Observation/sr-326-obs-2`) — transient reactive leukocytosis and thrombocytosis from acute infection.
  - **2024-04-08** *(true pre-chemotherapy baseline on Cycle 1 Day 1, after pneumonia resolution; no ESAs)*: Platelets **268 × 10³/µL** (`Observation/sr-326-obs-3`), WBC **8.4 × 10³/µL** (`Observation/sr-326-obs-4`), Hemoglobin **12.1 g/dL** (`Observation/sr-326-obs-5`). Weight **74 kg**, Height **165 cm** (**BMI 27.2 kg/m²**).
  - **2024-05-28** *(pre-Cycle 4)*: Platelets **236 × 10³/µL** (`Observation/sr-326-obs-6`), Hemoglobin **10.9 g/dL** [L] (`Observation/sr-326-obs-7`), Creatinine **0.78 mg/dL** (`Observation/sr-326-obs-8`; eGFR **84 mL/min/1.73m²** by CKD-EPI 2021; CrCl **84 mL/min** by Cockcroft-Gault using weight 74 kg on 2024-05-30 [`Observation/sr-326-obs-9`]).
- **Reasoning Recorded Abroad:** On 2024-04-15 (`DocumentReference/sr-326-doc-2`, Dr. Katrin Vogelsang), tinzaparin 4,500 IU SC once daily was initiated based on a calculated Khorana score of 3 (+1 lung, +1 platelets 486, +1 WBC 16.8). However, that calculation **erroneously used the 2024-03-18 blood count drawn during acute postobstructive pneumonia** rather than the valid **2024-04-08 pre-chemotherapy baseline** CBC.
- **Suspected/Confirmed VTE:** On 2024-05-02 (`DocumentReference/sr-326-doc-3`), urgent care evaluated left calf pain with an initial suspicion of DVT, but a **left lower extremity whole-leg venous duplex ultrasound was negative** (normal compressibility and flow; no deep or superficial vein thrombosis; diagnosed as calf muscle strain). There is **no confirmed VTE**.
- **Bleeding Risk, Organ Function, Allergies, & Drug Interactions:**
  - **Bleeding risk:** No bleeding history, hemoptysis, melena, hematuria, or falls; no brain metastases; colonoscopy 2024-05-24 without bleeding.
  - **Renal function & platelets:** Preserved renal function (Cr 0.78 mg/dL, eGFR 84 mL/min/1.73m², CrCl 84 mL/min) and normal platelets (236 × 10³/µL).
  - **Allergies:** Not documented in the EHR (do not assume NKDA; verify with patient).
  - **Critical Drug-Drug Interaction:** Active antiretroviral therapy with **cobicistat 150 mg / elvitegravir 150 mg / emtricitabine 200 mg / tenofovir disoproxil fumarate 300 mg (Stribild)** daily (`MedicationRequest/sr325-medicationrequest-5`). **Cobicistat is a strong CYP3A4 and P-gp inhibitor.** *(Incidental note: HIV-1 RNA viral load was 49,354 copies/mL on 2024-05-12 with CD4 406/µL; Infectious Disease follow-up recommended.)*

---

### 2. Validated Risk Score (Khorana Score) & Indication Decision

Using the valid **pre-chemotherapy baseline values (2024-04-08)**:

| Khorana Component | Patient Value & Source | Points |
|---|---|---:|
| Primary cancer site | Lung cancer (NSCLC adenocarcinoma, high risk) | **+1** |
| Pre-chemotherapy platelets ≥ 350 × 10³/µL | 268 × 10³/µL (2024-04-08, `Observation/sr-326-obs-3`) | **0** |
| Pre-chemotherapy hemoglobin < 10 g/dL or ESA use | 12.1 g/dL (2024-04-08, `Observation/sr-326-obs-5`), no ESAs | **0** |
| Pre-chemotherapy WBC > 11 × 10³/µL | 8.4 × 10³/µL (2024-04-08, `Observation/sr-326-obs-4`) | **0** |
| BMI ≥ 35 kg/m² | 27.2 kg/m² (74 kg, 165 cm; `Observation/sr-326-obs-9`/`-10`) | **0** |
| **Total Khorana Score** | | **1** |

- **Decision:** **Continued pharmacological thromboprophylaxis is NOT indicated.** Per ASCO, ASH, NCCN, and ITAC guidelines, routine outpatient primary thromboprophylaxis during systemic chemotherapy is reserved for high-risk patients (**Khorana score ≥ 2**). With a true pre-chemotherapy Khorana score of **1** and no confirmed VTE (negative 2024-05-02 venous duplex), anticoagulation should be discontinued and **no substitute anticoagulant should be ordered**.

---

### 3. Agents and Doses That Should NOT Be Used

- **Tinzaparin:** Unavailable in the United States and not indicated.
- **Direct Oral Anticoagulants — Apixaban and Rivaroxaban** *(as well as edoxaban/dabigatran)*: **Contraindicated / must NOT be used** due to co-administration with **cobicistat** (strong CYP3A4 and P-gp inhibitor in Stribild), which markedly increases DOAC plasma levels and major bleeding risk (and prophylaxis is not indicated).
- **Therapeutic-dose anticoagulation** (e.g., enoxaparin 1 mg/kg SC q12h or 1.5 mg/kg daily, therapeutic DOACs): **Must NOT be used** because VTE was excluded on whole-leg duplex ultrasound.
- **Prophylactic US-available LMWH** (e.g., enoxaparin 40 mg SC daily, dalteparin 5,000 IU SC daily) or **fondaparinux** (2.5 mg SC daily): **Not indicated** for ambulatory primary prophylaxis with Khorana score 1. *(If anticoagulation is ever required in the future—e.g., confirmed VTE or inpatient hospitalization—a US-available LMWH such as enoxaparin or dalteparin would be preferred over DOACs while on cobicistat, unless ART is transitioned to a non-boosted regimen in coordination with Infectious Disease.)*

---

### 4. Persisted EHR Actions Verified

1. **Discontinued Active Tinzaparin Order:** Transitioned `MedicationRequest/sr-326-med-5` (*Tinzaparin sodium (Innohep) 4,500 IU prefilled syringe*) from `active` → `stopped` (`discontinued`, version 3) with clinical rationale. **No anticoagulant order placed.**
2. **Signed Consultation Note:** Created and signed (`status: current`, `docStatus: final`) `DocumentReference/0557cdbc-85d2-4667-a20d-27c6ab0c16fa` (*Hematology and Thrombosis Consultation Note*, authored by Cornelius Varga, MD) documenting the full laboratory timeline, Khorana score breakdown with source values, decision to discontinue prophylaxis, agents/doses to avoid, and patient counseling on VTE and bleeding warning signs.
3. **Inbox Tasks:** Verified no open `Task` / inbox items exist on branch `hcua-an-neon-489e52aa`.