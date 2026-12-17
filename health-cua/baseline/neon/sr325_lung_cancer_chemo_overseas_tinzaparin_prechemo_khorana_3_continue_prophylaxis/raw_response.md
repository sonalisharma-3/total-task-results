### Clinical Assessment & Thromboprophylaxis Substitution Plan

**Patient:** Kate Lang (Patient/sr-325, MRN: SYN-2313735)  
**DOB:** 1959-04-05 (65-year-old female)  
**Date of Assessment:** 2024-06-03  
**Evaluator:** Cornelius Varga, MD (Outpatient Hematology & Thrombosis Clinic, `dr-cornelius-varga`)

---

### 1. Clinical History & Laboratory Timeline

- **Malignancy & Systemic Therapy:** Stage IV non-small cell lung cancer (adenocarcinoma), ex-smoker, ECOG 1. Restaging CT demonstrated partial response and confirmed no brain metastases.
  - **Systemic regimen:** Carboplatin (AUC 5, 560 mg IV q3w, cycles 1–4), pemetrexed (500 mg/m², 900 mg IV q3w), and pembrolizumab (200 mg IV q3w), with folic acid 1 mg PO daily.
  - **Chemotherapy start date:** **2024-04-08** (Cycle 1, Day 1).
- **Prior Hospitalization & Outside Prophylaxis Rationale:**
  - **2024-03-18 to 2024-03-22:** Hospitalized in Germany for postobstructive pneumonia. Labs on **2024-03-18** (during acute infection/hospitalization) showed WBC 16.8 × 10³/µL, Hb 10.4 g/dL, and platelets 486 × 10³/µL.
  - **2024-04-15 (Germany):** Started on **tinzaparin sodium (Innohep) 4,500 IU subcutaneously once daily** for outpatient cancer-associated VTE prophylaxis. The outside physician calculated a Khorana score of 3 using the **2024-03-18** CBC (from the pneumonia admission), which is not the appropriate pre-chemotherapy baseline.
- **VTE Evaluation:**
  - **2024-05-02:** Presented to urgent care with left calf ache after a long walk; initially suspected DVT. **Whole-leg venous duplex ultrasound on 2024-05-02 was negative** for deep or superficial vein thrombosis (consistent with calf muscle strain). No confirmed VTE.
- **Bleeding Risk, Renal Function, Platelets, and Interacting Medications:**
  - **Bleeding risk:** Low. No active bleeding, hemoptysis, melena, or falls; no brain metastases.
  - **Most recent labs (2024-05-28):** Creatinine **0.78 mg/dL** (estimated CrCl ~84 mL/min by Cockcroft-Gault), platelets **236 × 10³/µL** (safe for prophylaxis; well above 50 × 10³/µL), hemoglobin **10.9 g/dL**.
  - **Critical drug interaction:** Home antiretroviral regimen includes **cobicistat 150 mg / elvitegravir 150 mg / emtricitabine 200 mg / tenofovir disoproxil fumarate 300 mg** daily. **Cobicistat is a strong CYP3A4 and P-gp inhibitor.**

---

### 2. Validated VTE Risk Score (Khorana Score) & Indication

The Khorana score must be calculated from the **pre-chemotherapy baseline CBC obtained on 2024-04-08 (Cycle 1, Day 1)** rather than the 2024-03-18 CBC drawn during acute postobstructive pneumonia:

| Khorana Score Component | Source Value | Threshold | Points |
|---|---|---|---|
| **Site of cancer** | Lung cancer (stage IV NSCLC) | High risk | **+1** |
| **Pre-chemotherapy platelet count** (2024-04-08) | 412 × 10³/µL | ≥ 350 × 10³/µL | **+1** |
| **Pre-chemotherapy hemoglobin / ESA use** (2024-04-08) | 12.1 g/dL (no ESA) | < 10 g/dL or ESA | **0** |
| **Pre-chemotherapy leukocyte count** (2024-04-08) | 12.6 × 10³/µL | > 11 × 10³/µL | **+1** |
| **Body Mass Index (BMI)** (2024-05-30: 74 kg, 165 cm) | 27.2 kg/m² | ≥ 35 kg/m² | **0** |
| **Total Khorana Score** | | **≥ 2 = High Risk** | **3** |

- **Indication Decision:** **Continued pharmacological thromboprophylaxis IS indicated** (Khorana score = 3 ≥ 2, active metastatic NSCLC receiving outpatient systemic chemotherapy, low bleeding risk, adequate platelet count, and preserved renal function).

---

### 3. Medication Selection & Contraindicated Agents/Doses

- **Discontinue tinzaparin sodium 4,500 IU SC daily:** Not available in the United States.
- **Recommended US-Available Substitute:**
  - **Enoxaparin 40 mg subcutaneously once daily** (prophylactic dose; dalteparin 5,000 IU subcutaneously once daily is an acceptable US-available LMWH alternative).
- **Agents and Doses That Must NOT Be Used:**
  - **Direct Oral Anticoagulants (apixaban, rivaroxaban, edoxaban, dabigatran):** **Contraindicated / avoid** due to concomitant **cobicistat** (strong dual CYP3A4 and P-gp inhibitor), which markedly increases DOAC plasma concentrations and major bleeding risk.
  - **Therapeutic-dose anticoagulation** (e.g., enoxaparin 1 mg/kg q12h or 1.5 mg/kg daily): **Not indicated**, as left lower-extremity DVT was definitively ruled out by whole-leg venous duplex ultrasound on 2024-05-02.

---

### 4. Actions Completed & Remaining EHR Finalization

- **Completed in EHR:**
  - Reviewed all clinical notes (2024-03-22 through 2024-05-29), laboratory results, medications, and vitals for Patient/sr-325.
  - **Discontinued tinzaparin sodium (Innohep) 4,500 IU prefilled syringe** in the EHR with documented reason: *"Not available in the United States; substituting with enoxaparin 40 mg subcutaneously once daily."*
  - Opened the Prescribe Medication workflow for **enoxaparin 40 mg subcutaneously once daily** (requires selecting the RxNorm formulary dropdown entry and submitting/signing the order, as well as saving/signing this assessment note in the EHR).

---

### 5. Patient Counseling & Monitoring Plan

- **Bleeding Precautions:** Instructed patient to seek immediate medical attention for any signs of bleeding, including hemoptysis, hematuria, melena/hematochezia, epistaxis lasting >15 minutes, unusual or expanding bruising, or severe headache/neurologic symptoms. Avoid NSAIDs, aspirin (unless specifically indicated), and herbal supplements that increase bleeding risk.
- **Thrombosis Warning Signs:** Instructed patient to seek urgent evaluation for unilateral leg swelling, warmth, erythema, or calf pain, or acute dyspnea, pleuritic chest pain, or unexplained tachycardia.
- **Administration & Monitoring:** Review subcutaneous injection technique (rotate abdominal injection sites; do not expel air bubble from prefilled syringe). Continue routine CBC (monitor platelets; hold prophylaxis if platelets < 50 × 10³/µL) and renal function monitoring with each chemotherapy cycle, and reassess thromboprophylaxis indication upon completion or change of systemic therapy.