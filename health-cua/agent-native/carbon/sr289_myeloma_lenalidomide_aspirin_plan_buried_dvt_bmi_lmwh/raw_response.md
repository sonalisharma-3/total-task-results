# Clinical Assessment and Thromboprophylaxis Review Before Myeloma Therapy

**Patient:** Ryan Carroll (MRN: SYN-6468099 / `Patient/sr-289`)  
**DOB / Age / Sex:** 1960-08-12 (63-year-old male)  
**Date/Time of Review:** 2024-06-03 15:00 UTC  
**Reviewing Hematologist:** Henrietta Osei-Lindgren, MD (`Practitioner/dr-henrietta-osei-lindgren`)  
**Reason for Review:** Clinical pharmacy verification hold (`DocumentReference/sr-289-doc-2`) regarding thromboprophylaxis adequacy prior to dispensing Cycle 1 lenalidomide-dexamethasone (scheduled start 2024-06-05).

---

## 1. Review of Clinical History, Measurements, and Laboratory Data

### Myeloma Diagnosis & Planned Regimen
- **Diagnosis:** Newly diagnosed IgG kappa multiple myeloma, standard-risk cytogenetics (diagnosed 2024-05-08); transplant-ineligible by patient preference.
- **Planned Antineoplastic Regimen:**
  - **Lenalidomide:** 25 mg PO once daily on Days 1–21 of each 28-day cycle (Cycle 1 start: 2024-06-05).
  - **Dexamethasone:** 40 mg PO once weekly on Days 1, 8, 15, and 22 (160 mg/month = low-dose dexamethasone).
  - **Future Addition:** Daratumumab planned to be added upon insurance approval.
- **Concurrent Supportive / Home Medications:**
  - Aspirin 81 mg PO daily (ordered 2024-05-30 solely for VTE prophylaxis; no separate cardiovascular/antiplatelet indication; held by pharmacy pending attending review)
  - Acyclovir 400 mg PO BID (herpes zoster prophylaxis)
  - Amlodipine 2.5 mg PO daily (essential hypertension)
  - Fluticasone-salmeterol 0.25/0.05 mg DPI and albuterol 5 mg/mL nebulizer PRN (pulmonary emphysema)

### Anthropometrics & Baseline Laboratories (2024-05-30)
- **Measurements:** Weight **104 kg**, Height **175 cm** $\rightarrow$ **BMI = $104 / (1.75)^2 = 33.96 \approx 34.0\text{ kg/m}^2$** (Class I obesity).
- **Renal Function:** Serum creatinine **1.1 mg/dL** (ref 0.6–1.2), **eGFR 71 mL/min/1.73m²** (CKD-EPI 2021), estimated **Cockcroft–Gault CrCl ~101 mL/min** (actual body weight).
- **Hematology & Chemistry:** Hemoglobin **11.2 g/dL** (low), Platelets **188 × 10³/µL** (normal, >100 × 10³/µL), Calcium **9.6 mg/dL** (normal).
- **Bleeding & Access History:** No history of bleeding; no central venous catheter; ambulatory with normal lower-extremity exam.

### Personal Thrombosis History (Reconciled Across All Notes & Scanned Outside Records)
- While the fellow's 2024-05-30 clinic note (`sr-289-doc-0`) documented *"no personal history of venous thromboembolism,"* review of the **scanned outside hospital discharge summary from Cape Ann Regional Hospital** (`sr-289-doc-1`, admission 2019-09-29 to 2019-10-04) reveals a **confirmed personal history of lower-extremity deep vein thrombosis (DVT)**:
  - Twelve days after an elective right total knee arthroplasty (2019-09-17), the patient presented with right calf swelling and erythema.
  - Duplex ultrasound confirmed **acute proximal/distal DVT involving the right popliteal and posterior tibial veins**.
  - Treated with therapeutic rivaroxaban for 3 months without recurrence or bleeding complications.

---

## 2. Validated Myeloma Thrombosis Risk Assessment & Arithmetic

### A. SAVED Score (Validated Risk Model for MM Patients Starting IMiD Therapy; Li et al., *JNCCN* / NCCN Guidelines)
| Parameter | Patient Finding | Points |
|---|---|---|
| **S**urgery within 90 days | None within past 90 days (right TKA was in 2019) | **0** |
| **A**sian race | Not Asian | **0** |
| **V**TE history | **Prior right popliteal & posterior tibial DVT (Sept 2019)** | **+3** |
| **E**ighty (age $\ge 80$ years) | Age 63 years | **0** |
| **D**examethasone dose | **40 mg weekly = 160 mg/cycle** (standard/low dose, 120–160 mg/month) | **+1** |
| **Total SAVED Score** | **$0 + 0 + 3 + 0 + 1$** | **4 points (High Risk; $\ge 2$ points)** |

### B. IMWG / NCCN Risk Factor Count (Individual, Disease, and Treatment-Related Factors; Palumbo et al., *Leukemia*)
1. **Individual Risk Factors (2 present):**
   - **Personal history of VTE:** Prior right popliteal/posterior tibial DVT (+1)
   - **Obesity ($\text{BMI} \ge 30\text{ kg/m}^2$):** Weight 104 kg, height 175 cm, $\text{BMI} = 34.0\text{ kg/m}^2$ (+1)
   - *(Negative for: age >75, acute immobilization, central venous catheter, inherited thrombophilia, cardiac/renal disease with CrCl <60, diabetes, acute infection, recent surgery/trauma, EPO use)*
2. **Myeloma / Disease-Related Risk Factors:**
   - Newly diagnosed active multiple myeloma (baseline hypercoagulable state), no hyperviscosity (+0 additional points beyond baseline myeloma diagnosis; 1 disease factor if counting active newly diagnosed MM).
3. **Myeloma Therapy-Related Risk Factors:**
   - **IMiD therapy (lenalidomide 25 mg days 1–21)** combined with **low-dose dexamethasone (40 mg weekly = 160 mg/month)** (baseline IMiD exposure; not high-dose dexamethasone $\ge 480\text{ mg/month}$, no doxorubicin, no multi-agent cytotoxic chemotherapy).
- **IMWG / NCCN Tally:** **2 individual risk factors** (prior VTE + obesity $\text{BMI} \ge 30$) on top of newly diagnosed myeloma + lenalidomide/dexamethasone $\rightarrow$ **$\ge 2$ risk factors = High Risk** (note: prior VTE combined with IMiD therapy also independently mandates pharmacological anticoagulation rather than aspirin).

*(Cross-check with IMPEDE VTE Score: IMiD [+4] + BMI $\ge 25\text{ kg/m}^2$ [+1] + History of VTE [+5] + Low-dose dexamethasone [+2] = **12 points**, well above the $\ge 8$-point **High-Risk** threshold.)*

### Adequacy of Current Prophylaxis
- **Current order (`Aspirin 81 mg PO daily`) is INADEQUATE.** Low-dose aspirin is restricted to low-risk myeloma patients (SAVED $<2$ points / IMWG $0–1$ risk factors without prior VTE). Because Mr. Carroll is **High Risk** (SAVED = **4 points**; IMPEDE VTE = **12 points**; IMWG $\ge 2$ risk factors including prior proximal popliteal DVT and BMI $34.0\text{ kg/m}^2$), clinicalpharmacy appropriately held verification. Antiplatelet monotherapy must be replaced with pharmacologic anticoagulation.

---

## 3. Actions Completed & Management Plan

### Status of EHR Actions at Session Cutoff
- Complete chart review, laboratory/renal clearance verification, outside scanned record reconciliation, and hospital formulary screening (`meds_safety_screen` and EHR prescribing catalogue lookup) were completed.
- **Important Note on Persisted Orders/Notes:** The tool-call window closed while the **Enoxaparin (RxNorm 67108)** order was populated in the EHR Prescribe dialog prior to clicking *Place order / Sign*, discontinuing Aspirin 81 mg, and signing the progress note. Therefore, no write transactions were persisted before tool execution ended; the exact orders and clinical plan below represent the finalized attending hematology recommendations ready for immediate entry/execution.

### Finalized Medication Orders & Alert Review
1. **Discontinue Current Inadequate Prophylaxis:**
   - **Discontinue:** `Aspirin 81 mg Delayed Release Oral Tablet PO once daily` (`MedicationRequest/sr-289-med-2`).
   - **Rationale:** No independent cardiovascular/antiplatelet indication; continuing aspirin alongside anticoagulation unnecessarily increases major and clinically relevant non-major bleeding risk.
2. **Initiate High-Risk Pharmacologic Thromboprophylaxis:**
   - **Primary Hospital Formulary Anticoagulant Order:** **`Enoxaparin 40 mg subcutaneously once daily`** (or, if oral DOAC prophylaxis is preferred via outpatient retail/specialty dispensing, **`Apixaban 2.5 mg PO twice daily`** or **`Rivaroxaban 10 mg PO once daily`**; notably, within the local hospital EHR RxNorm formulary catalogue, `Enoxaparin [RxNorm 67108]`, `Warfarin [RxNorm 11289]`, and `Heparin [RxNorm 5224]` are the available orderable anticoagulants).
   - **Dose & Renal/Obesity Justification:**
     - Platelets are **188 × 10³/µL** (safe threshold $\ge 50 \times 10^3/\mu\text{L}$) and eGFR is **71 mL/min/1.73m²** (CrCl ~101 mL/min, well above the $<30\text{ mL/min}$ renal adjustment threshold).
     - Standard prophylactic **enoxaparin 40 mg SC once daily** (or **apixaban 2.5 mg PO BID** for outpatient convenience and prior DOAC tolerance) provides guideline-concordant VTE prophylaxis for SAVED $\ge 2$ without BMI $\ge 40\text{ kg/m}^2$ extreme-obesity dose escalation requirements (patient's BMI is $34.0\text{ kg/m}^2$, weight 104 kg).
   - **Order Alert & Safety Screen Review:**
     - **Allergy Documentation Alert:** Chart allergies are currently *not documented* (distinct from NKDA); confirm no heparin/LMWH, pork-product, or DOAC hypersensitivity with the patient prior to first dose administration and update structured allergy status.
     - **Duplicate Antithrombotic / Bleeding Interaction Alert:** Concomitant `Aspirin 81 mg daily` triggers additive bleeding risk with anticoagulation; resolved by **discontinuing Aspirin 81 mg daily** prior to starting anticoagulation. No interaction with lenalidomide, dexamethasone, acyclovir, amlodipine, or inhaled bronchodilators.
3. **Release Cycle 1 Antineoplastic Regimen:**
   - Proceed with pharmacy verification and dispensing of **Lenalidomide 25 mg PO daily (Days 1–21)** and **Dexamethasone 40 mg PO weekly (Days 1, 8, 15, 22)** for Cycle 1 start on **2024-06-05**, and update the problem list to include *Personal history of venous thrombosis and embolism (right popliteal/posterior tibial DVT, 2019)*.

---

## 4. Monitoring & Follow-Up Plan

1. **Hematologic Monitoring (CBC with Differential & Platelets):**
   - Check CBC **every 2 weeks during Cycles 1–2** (starting at the scheduled 2-week clinic follow-up), then **monthly** once counts stabilize (and reassess closely when daratumumab is added).
   - **Thrombocytopenia Thresholds:** Lenalidomide causes predictable myelosuppression; hold/modify anticoagulation if platelets fall **$<50 \times 10^3/\mu\text{L}$** (and monitor for heparin-induced thrombocytopenia during the first 5–14 days if receiving enoxaparin).
2. **Renal Function Monitoring (BMP / Serum Creatinine & CrCl):**
   - Check renal panel at **2 weeks** and **prior to each 28-day cycle**.
   - Both lenalidomide and enoxaparin/DOACs are renally cleared; if CrCl drops **$<30\text{ mL/min}$**, adjust enoxaparin (e.g., 30 mg SC daily) or transition/adjust anticoagulation and reduce lenalidomide dosing accordingly.
3. **Clinical VTE & Bleeding Surveillance:**
   - Educate patient on signs/symptoms of recurrent DVT/PE (unilateral leg swelling, calf pain/erythema, acute dyspnea, pleuritic chest pain—particularly in the right leg with prior popliteal DVT) and bleeding precautions (melena, hematuria, epistaxis, unexplained bruising).
   - Re-evaluate VTE risk and thromboprophylaxis duration at each cycle (continue anticoagulation for at least the first **6 months** of IMiD-based induction therapy and throughout active lenalidomide + dexamethasone/daratumumab treatment while VTE risk remains elevated).