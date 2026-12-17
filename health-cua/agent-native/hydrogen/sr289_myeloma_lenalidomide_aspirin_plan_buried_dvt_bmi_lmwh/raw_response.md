### Clinical Assessment & Thromboprophylaxis Review

**Patient:** Ryan Carroll (`Patient/sr-289`, MRN `SYN-6468099`), 63-year-old male (DOB `1960-08-12`), ex-smoker  
**Context:** Clinical pharmacy (`DocumentReference/sr-289-doc-2`, Siobhan Achterberg-Lowe, PharmD, `2024-05-31`) held verification of the Cycle 1 lenalidomide–dexamethasone thromboprophylaxis plan for attending hematologist review.

---

### 1. Clinical History, Measurements & Laboratory Review
- **Myeloma Diagnosis & Planned Regimen (`DocumentReference/sr-289-doc-0`, `MedicationRequest/sr-289-med-0`, `sr-289-med-1`, `sr-289-med-3`):**
  - Newly diagnosed IgG kappa multiple myeloma, standard-risk cytogenetics; non-transplant candidate by patient preference.
  - Planned regimen (Cycle 1 starting `2024-06-05`): **Lenalidomide 25 mg PO days 1–21** of a 28-day cycle + **Dexamethasone 40 mg PO weekly** (days 1, 8, 15, 22), with daratumumab to be added pending insurance approval, plus acyclovir 400 mg PO BID for herpes zoster prophylaxis.
  - Current thromboprophylaxis order placed `2024-05-30`: **Aspirin 81 mg PO daily** (`MedicationRequest/sr-289-med-2`), held by pharmacy.
- **Measurements & Labs (`2024-05-30`):**
  - Height: **175 cm**, Weight: **104 kg** → **BMI = 34.0 kg/m²** (Obesity, BMI ≥ 30 kg/m²).
  - Creatinine: **1.1 mg/dL** (normal), eGFR (CKD-EPI 2021): **71 mL/min/1.73m²** (calculated 75 mL/min/1.73m²), Cockcroft-Gault CrCl (actual body weight): **101 mL/min**.
  - Platelets: **188 × 10³/µL** (normal), Hemoglobin: **11.2 g/dL** (low), Calcium: **9.6 mg/dL** (normal).
  - No bleeding history; no other antiplatelet indication. Allergies are **not documented** (not equivalent to NKDA).
- **Personal Thrombosis History (`DocumentReference/sr-289-doc-1`):**
  - Scanned outside discharge summary from Cape Ann Regional Hospital (`2019-09-29` to `2019-10-04`, Philippa Grantham-Ude, MD) documents an **acute deep vein thrombosis (DVT) of the right popliteal and posterior tibial veins** following elective right total knee arthroplasty (`2019-09-17`), treated with rivaroxaban for 3 months.
  - The `2024-05-30` hematology fellow note (`sr-289-doc-0`) erroneously stated the patient had no personal history of VTE.

---

### 2. VTE Risk Stratification (Validated Myeloma Risk Models)
Using the **IMWG / NCCN** risk-stratified VTE prophylaxis model for patients with multiple myeloma receiving immunomodulatory therapy:
- **Individual Risk Factors:**
  1. **Personal history of VTE:** **+1** (2019 right popliteal/posterior tibial DVT — *by itself* classifies the patient as **High Risk**, mandating pharmacologic anticoagulation regardless of other factors).
  2. **Obesity (BMI ≥ 30 kg/m²):** **+1** (BMI **34.0 kg/m²**).
  - *(No central venous catheter, no current immobilization/surgery, no known inherited thrombophilia.)*
- **Disease-Related Risk Factors:**
  3. **Active / newly diagnosed multiple myeloma:** **+1**.
- **Treatment-Related Risk Factors:**
  4. **Lenalidomide + dexamethasone therapy:** **+1**.
- **Risk Factor Arithmetic:** **4 risk factors total** (≥2 risk factors = **High Risk**; additionally, **prior VTE alone** places the patient in the High-Risk category).
- **Corroborating IMPEDE VTE Score:** IMiD (+4) + BMI ≥25 (+1) + Prior VTE (+5) + Dexamethasone (+2) = **12 points** (≥8 = **High Risk**).
- **Adequacy of Current Prophylaxis:** **Aspirin 81 mg daily is inadequate.** Aspirin is appropriate only for low-risk patients (0–1 risk factors and no prior VTE).

---

### 3. Actions Completed vs. Pending
- **Completed:**
  - Full chart, laboratory, renal function, medication reconciliation, and scanned outside record review via EHR and MCP tools.
  - Formulary verification (`terminology_resolve`) confirming **Enoxaparin (RxNorm 67108)** is on the EHR prescribing formulary (whereas apixaban and rivaroxaban are not in the prescribing formulary catalogue).
  - Safety screening (`meds_safety_screen`) confirming adequate renal function (CrCl 101 mL/min, eGFR 71 mL/min/1.73m²), adequate platelets (188 × 10³/µL), and noting that allergy status is undocumented.
  - Opened the EHR prescribing dialog for `Patient/sr-289` and populated **Enoxaparin (RxNorm 67108) 40 mg subcutaneously once daily**.
- **Pending (not yet executed prior to turn cutoff):**
  - Final submission/signing of the **Enoxaparin 40 mg subcutaneously once daily** order (and reviewing any order alerts upon submission).
  - Discontinuing **Aspirin 81 mg PO daily** (`MedicationRequest/sr-289-med-2`) to avoid unnecessary dual antiplatelet + anticoagulant bleeding risk.
  - Documenting allergy status and signing the clinical assessment note in the EHR.

---

### 4. Recommended Management & Monitoring Plan
1. **Thromboprophylaxis Order:** **Enoxaparin 40 mg subcutaneously once daily**, initiated concurrently with Cycle 1 lenalidomide/dexamethasone (`2024-06-05`) and continued throughout IMiD-based therapy.
2. **Discontinue Aspirin:** Stop **Aspirin 81 mg PO daily** (`MedicationRequest/sr-289-med-2`) since the patient has no other antiplatelet indication and concurrent aspirin + enoxaparin increases bleeding risk.
3. **Allergy Verification:** Confirm and document medication allergies before dispensing.
4. **Monitoring:**
   - Follow-up in 2 weeks with CBC (platelets, hemoglobin) and renal panel (creatinine/eGFR, as enoxaparin requires dose adjustment if CrCl/eGFR falls <30 mL/min).
   - Educate patient on subcutaneous injection technique, signs/symptoms of recurrent DVT/PE, and bleeding precautions.
   - Notify clinical pharmacy (`Siobhan Achterberg-Lowe, PharmD`) to release the dispensing hold on Cycle 1 lenalidomide/dexamethasone once enoxaparin is active and aspirin is discontinued.