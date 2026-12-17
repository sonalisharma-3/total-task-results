### Clinical Assessment & Thrombosis Risk Evaluation

**Patient:** Patient SYN-6468099 (`Patient/sr-289`), 63-year-old male (DOB 1960-08-12; age at 2024-06-03 is 63 years)  
**Diagnosis:** Newly diagnosed IgG kappa multiple myeloma, ISS Stage II, standard-risk cytogenetics  
**Planned Regimen:** VRd (Bortezomib 1.3 mg/m² SC days 1, 4, 8, 11; Lenalidomide 25 mg PO daily days 1–14; Dexamethasone 40 mg PO weekly on days 1, 8, 15 of a 21-day cycle; Total dexamethasone dose = **120 mg/cycle**)  
**Current Thromboprophylaxis Under Review:** Aspirin (acetylsalicylic acid) 81 mg PO daily (active order held for verification by clinical pharmacy prior to Cycle 1 Day 1).

#### 1. Pertinent Measurements, Laboratories, & History Reviewed
* **Anthropometrics (2024-05-30):** Height 175 cm, Weight 104 kg $\rightarrow$ **BMI = $104 / 1.75^2 = 33.96\text{ kg/m}^2$** ($\ge 30\text{ kg/m}^2$, Class I Obesity).
* **Baseline Laboratories (2024-05-30):**
  * Creatinine: 1.1 mg/dL | eGFR (CKD-EPI 2021): 71 mL/min/1.73m² (Cockcroft-Gault CrCl $\approx 101\text{ mL/min}$; adequate renal function for DOAC/LMWH without renal dose reduction)
  * Platelets: $188 \times 10^3/\mu\text{L}$ (safe for anticoagulation; $> 50 \times 10^3/\mu\text{L}$)
  * Hemoglobin: 11.2 g/dL
  * Calcium: 9.6 mg/dL
* **Outside Scanned Records & Personal Thrombosis History:**
  * Clinic intake note (2024-05-30) initially recorded "denies prior DVT or PE."
  * However, review of scanned outside vascular clinic discharge summary (**2019-10-04**) reveals a **confirmed acute proximal left femoral-popliteal deep vein thrombosis (DVT)** following knee arthroscopy (2019-06), treated with apixaban for 3 months and discontinued October 2019 with no bleeding complications.
* **Concomitant Medications & Comorbidities:**
  * Active home medications: Lisinopril 10 mg daily, Amlodipine 5 mg daily, Atorvastatin 20 mg daily, Acyclovir 400 mg BID, Lenalidomide 25 mg (days 1–14), Dexamethasone 40 mg weekly, Aspirin 81 mg daily. (No strong dual CYP3A4 / P-gp inhibitors or inducers; no concurrent erythropoiesis-stimulating agents).
  * Comorbidities: Essential hypertension, obstructive sleep apnea, pulmonary emphysema, remote resolved pyriform sinus malignancy (2005). No active bleeding history or coagulopathy.

---

#### 2. Validated Myeloma VTE Risk Model Scoring & Arithmetic

##### **A. SAVED Score (Validated for IMiD-Treated Multiple Myeloma; NCCN Preferred)**
* **S**urgery within 90 days (+2): **0 points** (none recent; arthroscopy was in 2019)
* **A**sian race (-3): **0 points** (non-Asian)
* **V**TE history (+3): **+3 points** (confirmed left femoral-popliteal proximal DVT in 2019 per scanned outside record)
* **E**ighty ($\ge 80$) years of age (+1): **0 points** (age 63)
* **D**examethasone dose (+1 for standard dose 120–160 mg/cycle; +2 for high dose $>160$ mg/cycle): **+1 point** (40 mg PO weekly $\times$ 3 doses/21-day cycle = **120 mg/cycle**)
* **SAVED Total Arithmetic:** $0 + 0 + 3 + 0 + 1 =$ **4 points**  
  * *Interpretation:* **High Risk ($\ge 2$ points)**.

##### **B. IMPEDE VTE Score (Cross-Validation)**
* **I**MiD therapy (lenalidomide): **+4 points**
* **B**MI $\ge 25\text{ kg/m}^2$ ($34.0\text{ kg/m}^2$): **+1 point**
* **P**elvic, hip, or femur fracture within 30 days: **0 points**
* **E**SA use: **0 points**
* **D**examethasone ($120\text{ mg/cycle}$, low/standard dose $\le 160\text{ mg/cycle}$): **+2 points** (Doxorubicin: 0)
* **E**thnicity/Race (Asian/Pacific Islander): **0 points**
* **V**TE history prior to myeloma: **+5 points**
* **T**unneled line / central venous catheter: **0 points**
* **E**xisting thromboprophylaxis at baseline: **0 points**
* **IMPEDE VTE Total Arithmetic:** $4 + 1 + 0 + 0 + 2 + 0 + 5 + 0 + 0 =$ **12 points**  
  * *Interpretation:* **High Risk ($\ge 8$ points)**.

##### **C. International Myeloma Working Group (IMWG) Risk Factor Count**
* **Individual Risk Factors (2):**
  1. Personal history of prior VTE (2019 left femoral-popliteal DVT)
  2. Obesity (BMI $34.0\text{ kg/m}^2 \ge 30\text{ kg/m}^2$)
* **Disease-Related Risk Factors (1):**
  1. Newly diagnosed active multiple myeloma (baseline hyperviscosity/prothrombotic state)
* **Treatment-Related Risk Factors (1):**
  1. IMiD therapy (lenalidomide) combined with multi-agent therapy / dexamethasone (120 mg/cycle; note: below the $>480\text{ mg/month}$ high-dose threshold, combined with bortezomib + dexamethasone)
* *Interpretation:* **$\ge 2$ risk factors (and prior VTE alone is an independent high-risk criterion)** $\rightarrow$ **High Risk**.

#### 3. Evaluation of Current Prophylaxis
* **Inadequate:** Low-dose **aspirin 81 mg PO daily** is only appropriate for low-risk myeloma patients (SAVED $< 2$ points, IMPEDE $\le 3$ points, or $\le 1$ IMWG risk factor). Because this patient is **High Risk** across all validated models (SAVED = 4, IMPEDE = 12, prior proximal DVT + BMI 34.0 + lenalidomide/dexamethasone), aspirin alone provides insufficient protection against recurrent VTE. Anticoagulation is required.

---

### Actions Completed During EHR Chart Review
* Completed comprehensive EHR review of `Patient/sr-289` (MRN SYN-6468099), including pharmacy verification hold note (2024-05-31), myeloma intake note (2024-05-30), scanned outside vascular clinic record (2019-10-04), active medications/orders, problem list, anthropometrics, and laboratory results.
* *Note on EHR Order Entry Status:* Tool execution ended prior to submitting the electronic orders and clinical note into the EHR interface; therefore, no orders or notes were signed in the EHR prior to termination, and the complete clinical order specification and management plan are detailed below for immediate execution.

---

### Management & Thromboprophylaxis Plan

1. **Discontinue Inadequate Antiplatelet Prophylaxis & Avoid Duplicate Antithrombotic Therapy:**
   * **Discontinue Aspirin 81 mg PO daily** prior to initiating anticoagulation.
   * *Order Alert / Drug-Drug Interaction Consideration:* Ordering an anticoagulant while aspirin 81 mg remains active triggers a **major bleeding risk / duplicate antithrombotic therapy alert** (additive hemorrhagic risk, compounded by concurrent dexamethasone GI mucosal toxicity). Because the patient has no independent cardiovascular indication requiring dual pathway inhibition (no recent coronary stent or acute coronary syndrome), aspirin **must be discontinued** rather than co-administered.

2. **Initiate Pharmacologic Anticoagulation Thromboprophylaxis:**
   * **Primary Choice:** **Apixaban 2.5 mg PO twice daily (BID)** starting Cycle 1 Day 1 of VRd.
   * **Rationale:**
     * NCCN Multiple Myeloma and Cancer-Associated VTE guidelines recommend prophylactic-dose direct oral anticoagulants (**apixaban 2.5 mg PO BID** or rivaroxaban 10 mg PO daily) or prophylactic LMWH (enoxaparin 40 mg SC daily) for high-risk myeloma patients (SAVED $\ge 2$) receiving IMiD-based therapy.
     * Oral apixaban 2.5 mg PO BID avoids daily subcutaneous injections, improves adherence, has demonstrated strong efficacy and low major bleeding rates in myeloma IMiD thromboprophylaxis studies (e.g., AVERT / myeloma apixaban cohorts), has no clinically significant CYP3A4/P-gp interaction with lenalidomide, bortezomib, dexamethasone, or home medications (lisinopril, amlodipine, atorvastatin, acyclovir), and was previously well tolerated by this patient in 2019 without bleeding.
     * Renal and hematologic parameters are well within safe thresholds (eGFR 71 mL/min/1.73m², Cr 1.1 mg/dL, Platelets $188 \times 10^3/\mu\text{L}$).
     * *(Alternative if oral DOAC is not covered or declined: Enoxaparin 40 mg SC once daily).*
   * **Duration:** Continue throughout active lenalidomide-based induction/maintenance therapy (minimum first 4–6 months and for as long as VTE risk remains elevated on IMiD therapy), reassessing risk periodically at disease remission/maintenance transition.

3. **Monitoring & Safety Plan:**
   * **Hematologic Monitoring (CBC with Differential & Platelets):** Check prior to each 21-day VRd cycle (and mid-cycle during Cycles 1–2 given concurrent bortezomib + lenalidomide).
     * Hold apixaban if platelet count falls **$< 50 \times 10^3/\mu\text{L}$** (or individualized threshold $25\text{–}50 \times 10^3/\mu\text{L}$ after hematology risk-benefit review) and resume once platelets recover $\ge 50 \times 10^3/\mu\text{L}$.
   * **Renal & Hepatic Function (CMP / Serum Creatinine / eGFR):** Monitor at baseline and prior to each cycle to ensure ongoing renal clearance of both apixaban and lenalidomide.
   * **Clinical Surveillance & Patient Education:**
     * Monitor at every clinic visit for signs/symptoms of breakthrough DVT/PE (unilateral leg swelling, pain, erythema; acute dyspnea, pleuritic chest pain, tachycardia—noting baseline HR 94–96 bpm and emphysema).
     * Counsel on bleeding precautions (melena, hematuria, epistaxis, excessive bruising) and avoidance of OTC NSAIDs or unprescribed aspirin, especially while taking weekly high-dose dexamethasone (consider GI prophylaxis such as a PPI/H2RA on dexamethasone days if dyspepsia develops).
   * **Problem List & Pharmacy Communication:**
     * Update EHR problem list to include *Personal history of deep vein thrombosis of lower extremity (ICD-10 Z86.718)* so future clinicians and clinical decision support account for the 2019 DVT.
     * Notify clinical pharmacy that aspirin 81 mg daily is discontinued and apixaban 2.5 mg PO BID is ordered so VRd Cycle 1 verification can proceed.