### Final Clinical Assessment, Actions Completed, and Management Plan

**Patient:** Kate Lang (Patient SYN-4144744 / `Patient/sr-326`)  
**DOB / Age / Sex:** 1959-04-05 (65-year-old female)  
**Date/Time of Consultation:** 2024-06-03T15:00:00+00:00  
**Consulting Hematologist:** Cornelius Varga, MD (`Practitioner/dr-cornelius-varga`), Outpatient Hematology & Thrombosis Clinic  

---

#### 1. Review of Clinical History & Timeline

- **Malignancy & Systemic Therapy:**
  - **Diagnosis:** Stage IV non-small cell lung cancer (NSCLC), adenocarcinoma (4.1 cm right lower lobe primary mass, mediastinal lymphadenopathy, left adrenal metastasis; EGFR/ALK/ROS1 negative, PD-L1 30%; brain MRI and restaging confirmed no brain metastases).
  - **Chemotherapy Start Date (Cycle 1 Day 1):** **2024-04-08** (carboplatin AUC 5 [560 mg IV], pemetrexed 500 mg/m² [900 mg IV], and pembrolizumab 200 mg IV every 3 weeks, with daily folic acid 1 mg PO).
  - **Current Disease Status:** Partial response on restaging CT; ECOG performance status 1. Cycle 4 of carboplatin/pemetrexed/pembrolizumab is scheduled for **2024-06-05**, followed by pemetrexed-pembrolizumab maintenance. No erythropoiesis-stimulating agents (ESAs) have been administered.

- **Chronology of Laboratory Results Relative to Start of Chemotherapy (2024-04-08):**
  1. **2024-03-18 (21 days *prior* to chemotherapy, obtained during hospitalization 2024-03-15 to 2024-03-22 for acute right lower lobe postobstructive pneumonia treated with amoxicillin-clavulanate):**
     - Platelets: **486 × 10³/µL** (High; reactive thrombocytosis)
     - Leukocytes (WBC): **16.8 × 10³/µL** (High; acute infectious leukocytosis)
     - Hemoglobin: **10.4 g/dL** (Low)
  2. **2024-04-08 (Day 0 / true pre-chemotherapy baseline drawn immediately prior to Cycle 1 Day 1 infusions, after complete clinical resolution of postobstructive pneumonia):**
     - Platelets: **268 × 10³/µL** (Normal)
     - Leukocytes (WBC): **8.4 × 10³/µL** (Normal)
     - Hemoglobin: **12.1 g/dL** (Normal)
  3. **2024-04-15 (7 days *after* chemotherapy initiation):**
     - Serum Creatinine (outside note): **0.74 mg/dL**
  4. **2024-05-28 (50 days *after* chemotherapy initiation, prior to Cycle 4):**
     - Platelets: **236 × 10³/µL** (Normal)
     - Hemoglobin: **10.9 g/dL** (Low)
     - Serum Creatinine: **0.78 mg/dL** (Normal)

- **Reasoning Recorded Abroad for Starting Prophylaxis:**
  - On **2024-04-15** (one week *after* Cycle 1 Day 1), the outside medical oncologist in Germany (Dr. Katrin Vogelsang) initiated **tinzaparin (Innohep) 4,500 IU subcutaneously once daily** for primary ambulatory VTE prophylaxis.
  - This decision was based on an **erroneously calculated Khorana score of 3** (lung cancer = 1, platelets ≥350 × 10³/µL = 1, leukocytes >11 × 10³/µL = 1) using the **2024-03-18** inpatient CBC obtained during acute postobstructive pneumonia, rather than the true pre-chemotherapy baseline CBC from **2024-04-08** after pneumonia had resolved.

- **Venous Thrombosis History, Bleeding Risk, Organ Function, and Interacting Medications:**
  - **Suspected/Confirmed VTE:** **None.** No prior history of DVT or PE. On **2024-05-02**, she presented to urgent care with 2 days of left calf ache after a long walk; a whole-leg left lower extremity venous duplex ultrasound showed normal compressibility and flow with **no deep or superficial vein thrombosis** (diagnosed as gastrocnemius muscle strain).
  - **Bleeding Risk:** Low baseline clinical bleeding risk (no history of major bleeding, hemoptysis, melena, hematuria, or falls; no CNS metastases; recent colonoscopy on 2024-05-24 without reported complications).
  - **Renal Function & Platelets:** Preserved renal function—latest creatinine **0.78 mg/dL** on 2024-05-28 (CKD-EPI eGFR ~84 mL/min/1.73 m²; Cockcroft–Gault CrCl ~84 mL/min at weight 74 kg). Latest platelet count **236 × 10³/µL** on 2024-05-28 (adequate, >50–100 × 10³/µL).
  - **Concomitant Medications & Crucial Drug–Drug Interaction:** Active medications include **cobicistat 150 mg / elvitegravir 150 mg / emtricitabine 200 mg / tenofovir disoproxil fumarate 300 mg (Stribild)** PO daily (for HIV; CD4 406 /µL, HIV-1 RNA 49,354 copies/mL on 2024-05-12), lisinopril 10 mg PO daily, folic acid 1 mg PO daily, and carboplatin/pemetrexed/pembrolizumab. **Cobicistat is a potent CYP3A4 and P-glycoprotein (P-gp) inhibitor**, creating major pharmacokinetic interactions with direct oral anticoagulants (DOACs).

---

#### 2. Validated VTE Risk Score Calculation (Khorana Score) & Indication Determination

The **Khorana Risk Score** is validated specifically using **pre-chemotherapy baseline blood counts** collected prior to initiating a new systemic chemotherapy regimen, unconfounded by acute infection. Using the true pre-chemotherapy labs from **2024-04-08** (Cycle 1 Day 1) and anthropometrics (weight 74 kg, height 165 cm):

| Khorana Score Component | Criteria for Points | Patient's Pre-Chemotherapy Source Value | Points |
| :--- | :--- | :--- | :---: |
| ** Primary Site of Cancer** | Very high risk (stomach, pancreas) = 2; High risk (lung, lymphoma, gynecologic, bladder, testicular) = 1 | **Lung adenocarcinoma (Stage IV NSCLC)** | **+1** |
| **Pre-chemotherapy Platelet Count** | ≥ 350 × 10³/µL = 1 | **268 × 10³/µL** (2024-04-08; `Observation/sr-326-obs-3`) | **0** |
| **Pre-chemotherapy Hemoglobin or ESA Use** | Hemoglobin < 10.0 g/dL or use of RBC growth factors (ESAs) = 1 | **12.1 g/dL**, no ESA use (2024-04-08; `Observation/sr-326-obs-5`) *(Note: even on 2024-03-18 [10.4 g/dL] and 2024-05-28 [10.9 g/dL], Hgb remained ≥10.0 g/dL)* | **0** |
| **Pre-chemotherapy Leukocyte Count** | > 11.0 × 10³/µL = 1 | **8.4 × 10³/µL** (2024-04-08; `Observation/sr-326-obs-4`) | **0** |
| **Body Mass Index (BMI)** | ≥ 35 kg/m² = 1 | **27.2 kg/m²** (Weight 74 kg, Height 165 cm on 2024-04-08 & 2024-05-30) | **0** |
| **Total True Khorana Score** | | **Low-to-Intermediate Risk (< 2 points)** | **1** |

- **Indication Decision:** **Continued pharmacological VTE prophylaxis is NOT indicated.**  
  - Per ASCO, ASH, NCCN, and ISTH guidelines (as well as the AVERT and CASSINI trial criteria), primary ambulatory thromboprophylaxis during outpatient chemotherapy is restricted to high-risk outpatients with a **Khorana score ≥ 2** (or very-high-risk tumor types such as advanced pancreatic cancer).
  - With a true pre-chemotherapy Khorana score of **1**, no history of prior or active VTE (negative whole-leg duplex on 2024-05-02), good ambulatory status (ECOG 1), and non-thrombogenic maintenance therapy ahead, routine pharmacological thromboprophylaxis does not provide net clinical benefit and unnecessarily exposes the patient to bleeding risk and daily injections.

---

#### 3. Actions Completed & Agents/Doses to Avoid

- **EHR Orders Executed:**
  - **Discontinued Tinzaparin:** `MedicationRequest/sr-326-med-5` (*Tinzaparin sodium [Innohep] 4,500 IU prefilled syringe subcutaneously once daily*) was formally transitioned to **discontinued (`stopped`)** (version 3 committed on branch `hcua-v2-an-carbon-0c744dbe`) with documented clinical rationale.
  - **No Substitute Anticoagulant Ordered:** Because primary thromboprophylaxis is **not indicated** (Khorana score = 1), **no US-available substitute anticoagulant (neither LMWH nor DOAC) was ordered.**

- **Agents and Doses That Should NOT Be Used:**
  1. **Tinzaparin (any dose):** Discontinued/unavailable in the United States market and not indicated.
  2. **Rivaroxaban (e.g., 10 mg PO daily prophylactic or 15–20 mg therapeutic) & Apixaban (e.g., 2.5 mg PO BID prophylactic or 5–10 mg BID therapeutic) / Edoxaban / Dabigatran:** **Should NOT be used** due to a major drug–drug interaction with **cobicistat** (in her daily Stribild regimen). Cobicistat strongly inhibits **CYP3A4 and P-gp**, markedly increasing systemic exposure to rivaroxaban and apixaban and elevating major bleeding risk:
     - *Rivaroxaban* is explicitly **avoided** with combined strong CYP3A4 and P-gp inhibitors (cobicistat).
     - *Apixaban* at **2.5 mg PO BID** cannot be safely dose-reduced further in the US (FDA labeling mandates avoiding concomitant use with combined strong CYP3A4/P-gp inhibitors when the intended apixaban dose is 2.5 mg BID, and cutting 5 mg BID in half applies only to therapeutic VTE/AF dosing, not primary prophylaxis).
  3. **Enoxaparin (e.g., 40 mg SC daily prophylactic or 1 mg/kg BID / 1.5 mg/kg daily therapeutic), Dalteparin (e.g., 5,000 IU SC daily prophylactic or 200 IU/kg daily therapeutic), Fondaparinux, Unfractionated Heparin, Warfarin, or Aspirin:**
     - Parenteral LMWHs (enoxaparin, dalteparin) are **not indicated** here because primary VTE prophylaxis is unindicated at Khorana score = 1. *(Note: If parenteral anticoagulation were ever truly required in the future—for instance, during an acute inpatient admission or confirmed acute VTE—LMWH such as enoxaparin or dalteparin would be preferred over DOACs because LMWH bypasses CYP3A4/P-gp inhibition from cobicistat and her CrCl is ~84 mL/min.)*
     - **Therapeutic-dose anticoagulation** of any agent must not be used because the patient has **no confirmed VTE** (2024-05-02 duplex negative).
     - **Warfarin** (also subject to CYP/cobicistat interactions and chemotherapy-induced INR instability) and **aspirin** are not recommended for primary VTE prophylaxis in solid-tumor chemotherapy.

---

#### 4. Management Plan & Patient Counseling

1. **Stop Pharmacological Thromboprophylaxis:** Instruct patient to stop subcutaneous tinzaparin injections immediately; do not initiate a US-available anticoagulant substitute.
2. **Proceed with Oncology Care:** Cleared from a hematology/thrombosis standpoint to proceed with Cycle 4 of carboplatin, pemetrexed, and pembrolizumab on **2024-06-05**, followed by pemetrexed-pembrolizumab maintenance.
3. **Non-Pharmacological Measures & Ongoing Reassessment:** Encourage regular ambulation and adequate hydration. Reassess VTE risk if hospitalized for acute medical illness, immobilized, undergoing surgery, or starting a new systemic regimen. Coordinate with Infectious Diseases/HIV provider regarding her detectable HIV-1 viral load (49,354 copies/mL on 2024-05-12) while on Stribild.
4. **Patient Counseling on Thrombosis & Bleeding Warning Signs:**
   - **Thrombosis Red Flags (DVT/PE):** Seek prompt medical evaluation or emergency care for new or worsening unilateral leg/calf/thigh/arm swelling, persistent cramping pain or tenderness, localized warmth or erythema (DVT), or acute shortness of breath, pleuritic chest pain, unexplained tachycardia, lightheadedness/syncope, or hemoptysis (PE).
   - **Bleeding Precautions:** Although stopping tinzaparin lowers her bleeding risk (residual anti-Xa activity resolves within ~24 hours given normal renal function), chemotherapy-associated thrombocytopenia can still occur. Seek urgent care for black/tarry stools (melena), bright red blood per rectum, hematuria, coffee-ground emesis, coughing up blood, prolonged nose/gum bleeding (>10–15 minutes), unexplained large bruises, or sudden severe headache, confusion, visual changes, or any head trauma/fall. Avoid OTC NSAIDs (e.g., ibuprofen, naproxen) and non-prescribed aspirin without oncology/hematology approval.