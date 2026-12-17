# Outpatient Hematology & Thrombosis Consultation Assessment and Management Plan

**Date/Time:** 2024-06-03 15:00 UTC  
**Consultant:** Cornelius Varga, MD (`Practitioner/dr-cornelius-varga`) — Outpatient Hematology and Thrombosis Clinic  
**Patient:** Kate Lang (MRN: `SYN-2313735` / `Patient/sr-325`), 65-year-old female (DOB: 1959-04-05)

---

## 1. Clinical History & Laboratory Review

### Malignancy and Systemic Treatment
- **Diagnosis:** Stage IV non-small cell lung cancer (NSCLC), adenocarcinoma (4.1 cm right lower lobe mass, mediastinal lymphadenopathy, left adrenal metastasis; EGFR/ALK/ROS1 negative, PD-L1 30%; brain MRI and restaging imaging negative for brain metastases).
- **Systemic Therapy:** Initiated **2024-04-08** (Cycle 1 Day 1) in Germany with **carboplatin AUC 5 (560 mg IV), pemetrexed 500 mg/m² (900 mg IV), and pembrolizumab 200 mg IV every 3 weeks**, with daily oral folic acid 1 mg started 2024-04-01. Restaging CT in May 2024 demonstrated partial response; ECOG performance status is 1.

### Laboratory Timeline Relative to Chemotherapy Start (2024-04-08)
1. **2024-03-18 (21 days *prior* to chemotherapy; drawn during hospitalization 2024-03-15 to 2024-03-22 for right lower lobe postobstructive pneumonia treated with amoxicillin-clavulanate):**
   - Platelets: **486 × 10³/µL** (High)
   - Leukocytes: **16.8 × 10³/µL** (High)
   - Hemoglobin: **10.4 g/dL** (Low)
2. **2024-04-08 (Day 0 — immediate pre-chemotherapy baseline on Cycle 1 Day 1, after resolution of postobstructive pneumonia; no erythropoiesis-stimulating agents administered):**
   - Platelets: **412 × 10³/µL** (High)
   - Leukocytes: **12.6 × 10³/µL** (High)
   - Hemoglobin: **12.1 g/dL** (Normal)
   - Weight: **74 kg**, Height: **165 cm** (BMI **27.2 kg/m²**)
3. **2024-04-15 (7 days *after* Cycle 1 Day 1, at outside VTE prophylaxis visit):**
   - Serum Creatinine: **0.74 mg/dL**
4. **2024-05-28 to 2024-05-30 (50–52 days *after* chemotherapy initiation; US transfer-of-care evaluation):**
   - Platelets (2024-05-28): **236 × 10³/µL** (Normal)
   - Hemoglobin (2024-05-28): **10.9 g/dL** (Low)
   - Serum Creatinine (2024-05-28): **0.78 mg/dL** (Normal; CKD-EPI 2021 eGFR **84 mL/min/1.73 m²**; Cockcroft–Gault CrCl **84 mL/min** at 74 kg)
   - Weight/Height (2024-05-30): **74 kg**, **165 cm** (BMI **27.2 kg/m²**)

### Outside Reasoning Recorded Abroad
- On **2024-04-15** (1 week after Cycle 1 Day 1), Dr. Katrin Vogelsang (Medical Oncology, Germany) initiated **tinzaparin sodium (Innohep) 4,500 IU subcutaneously once daily** for the duration of chemotherapy.
- Dr. Vogelsang documented a **Khorana score of 3** (lung cancer +1, platelets +1, leukocytes +1) using the **2024-03-18** inpatient CBC obtained during acute postobstructive pneumonia, noting intact renal function (Cr 0.74 mg/dL) and absence of bleeding history.
- *Clinical Critique of Source Labs:* Although the 2024-03-18 CBC was confounded by acute bacterial pneumonia (reactive leukocytosis/thrombocytosis), recalculation using the true **pre-chemotherapy baseline CBC on 2024-04-08** (after pneumonia resolution, immediately prior to Cycle 1 Day 1 infusion) yields the **exact same Khorana score of 3** because both platelets (412 × 10³/µL ≥ 350 × 10³/µL) and leukocytes (12.6 × 10³/µL > 11 × 10³/µL) remained above the validated thresholds.

### Thrombosis History, Bleeding Risk, Organ Function & Drug Interactions
- **Suspected/Confirmed VTE:** **Negative for VTE.** On **2024-05-02**, she presented to urgent care with 2 days of left calf ache after a long walk; DVT was suspected at triage, but same-day **whole-leg venous duplex ultrasound ruled out deep or superficial vein thrombosis** (diagnosed as left gastrocnemius muscle strain). Therefore, she requires **primary prophylactic**—not therapeutic—anticoagulation.
- **Bleeding Risk:** **Low.** No history of bleeding, hemoptysis, melena, hematochezia, hematuria, or falls; brain metastases excluded by MRI and restaging imaging; current platelet count normal at **236 × 10³/µL** (>50 × 10³/µL); intact renal function (Cr **0.78 mg/dL**, CrCl **84 mL/min**).
- **Interacting Medications:** Active home medications include **cobicistat 150 mg / elvitegravir 150 mg / emtricitabine 200 mg / tenofovir disoproxil fumarate 300 mg** (Stribild) PO daily, lisinopril 10 mg PO daily, folic acid 1 mg PO daily, and carboplatin/pemetrexed/pembrolizumab. **Cobicistat is a potent CYP3A4 and P-glycoprotein (P-gp) inhibitor**, creating a major drug–drug interaction with direct oral factor Xa inhibitors.

---

## 2. Validated VTE Risk Score Calculation & Indication

### Khorana Risk Score for Chemotherapy-Associated VTE
Calculated strictly from the **true pre-chemotherapy baseline values on 2024-04-08** (Cycle 1 Day 1, prior to chemotherapy administration and post-resolution of pneumonia):

| Khorana Component | Threshold for Points | Patient Source Value (Date / Record) | Points |
|---|---|---|---|
| **Site of cancer** | Very high risk (+2: stomach, pancreas); High risk (+1: lung, lymphoma, gynecologic, bladder, testicular) | **Lung adenocarcinoma, Stage IV** (`Condition/sr-325-cond-0`) | **+1** |
| **Pre-chemotherapy platelet count** | ≥ 350 × 10³/µL (+1) | **412 × 10³/µL** (`2024-04-08`, `Observation/sr-325-obs-3`) | **+1** |
| **Pre-chemotherapy leukocyte count** | > 11 × 10³/µL (+1) | **12.6 × 10³/µL** (`2024-04-08`, `Observation/sr-325-obs-4`) | **+1** |
| **Pre-chemotherapy hemoglobin or ESA use** | Hemoglobin < 10 g/dL or use of erythropoiesis-stimulating agents (+1) | **Hemoglobin 12.1 g/dL** (`2024-04-08`, `Observation/sr-325-obs-5`); **no ESA use** (`sr-325-doc-1`) | **0** |
| **Body Mass Index (BMI)** | ≥ 35 kg/m² (+1) | **27.2 kg/m²** (Weight 74 kg, Height 165 cm on `2024-04-08` & `2024-05-30`) | **0** |
| **Total Khorana Score** | **High Risk ≥ 3** (Intermediate ≥ 2) | **Validated Pre-Chemotherapy Score** | **3 (High Risk)** |

*(Note: Post-treatment counts from 2024-05-28 [platelets 236 × 10³/µL, Hb 10.9 g/dL] reflect ongoing myelosuppressive chemotherapy effect and are used for safety monitoring, whereas the Khorana score is validated strictly on pre-chemotherapy baseline values.)*

### Decision on Continued Prophylaxis
- **Continued pharmacological VTE prophylaxis IS INDICATED.** With a validated pre-chemotherapy **Khorana score of 3 (high risk)**, active metastatic lung adenocarcinoma receiving platinum-based systemic chemotherapy, low bleeding risk, normal platelets (236 × 10³/µL), and normal renal function (CrCl 84 mL/min), major guidelines (ASCO, ASH, NCCN, ITAC) support outpatient pharmacological thromboprophylaxis during systemic chemotherapy. Because **tinzaparin (Innohep) was discontinued from the US market**, substitution to a US-available parenteral LMWH is required.

---

## 3. Substitution Plan & Agents/Doses to Avoid

### Recommended US-Available Substitute Order
- **Discontinue:** **Tinzaparin sodium (Innohep) 4,500 IU subcutaneously once daily** (unavailable in the United States; avoid duplicate LMWH therapy; start substitute 24 hours after final tinzaparin injection).
- **Order:** **Enoxaparin sodium (Lovenox; RxNorm `67108`) 40 mg subcutaneously once daily** for outpatient primary VTE prophylaxis while receiving active systemic chemotherapy.
  - *Rationale:* FDA-approved, widely available US LMWH formulary agent with no CYP3A4 or P-gp metabolism (no interaction with cobicistat), standard fixed prophylactic dosing appropriate for body weight 74 kg (BMI 27.2 kg/m²) and CrCl 84 mL/min, and safe at platelet count 236 × 10³/µL. *(Dalteparin 5,000 IU SC once daily is also an acceptable US-marketed LMWH class alternative where on formulary, whereas enoxaparin 40 mg SC daily is directly available on this hospital's formulary.)*

### Agents and Doses That Must NOT Be Used
1. **Apixaban (2.5 mg PO BID) and Rivaroxaban (10 mg PO daily) — AVOID / CONTRAINDICATED FOR PROPHYLAXIS HERE:** Although studied in AVERT and CASSINI for ambulatory cancer VTE prophylaxis (Khorana ≥ 2), both are substrates of **CYP3A4 and P-gp**. Concurrent **cobicistat 150 mg daily** (strong CYP3A4 and P-gp inhibitor) markedly increases apixaban and rivaroxaban systemic exposure and bleeding risk; low-dose prophylactic regimens cannot be safely dose-reduced around strong dual CYP3A4/P-gp inhibitors.
2. **Dabigatran and Edoxaban — AVOID:** Not indicated/validated for primary ambulatory cancer VTE prophylaxis in this setting, and both are major **P-gp substrates** that interact with cobicistat (increasing systemic anticoagulant exposure and bleeding risk).
3. **Tinzaparin (Innohep) — DO NOT RE-ORDER:** Discontinued / unavailable in the United States.
4. **Therapeutic-Dose Anticoagulation (e.g., Enoxaparin 1 mg/kg [~75 mg] SC BID or 1.5 mg/kg [~110 mg] SC daily) — DO NOT USE:** Deep and superficial vein thrombosis were definitively excluded by whole-leg venous duplex ultrasound on 2024-05-02; therapeutic dosing would expose the patient to unnecessary major bleeding risk.
5. **Renally Reduced Enoxaparin Dose (30 mg SC once daily) — DO NOT USE:** Reserved for severe renal impairment (CrCl < 30 mL/min); this patient has normal renal function (Cr 0.78 mg/dL, CrCl 84 mL/min), so 30 mg daily would be sub-prophylactic.
6. **Warfarin or Unfractionated Heparin (UFH 5,000 units SC BID/TID) — AVOID:** Warfarin has inferior efficacy/safety and CYP/dietary interactions during active chemotherapy; multi-dose daily SC UFH is impractical and not guideline-recommended for ambulatory chemotherapy prophylaxis.

---

## 4. Actions Completed vs. Remaining EHR Sign-Off Note

- **Chart Review & Calculations Completed:** Full review of all 5 clinical notes (translated German inpatient discharge summary, Cycle 1 oncology note, outside thromboprophylaxis note, 2024-05-02 urgent care duplex evaluation, and 2024-05-29 thoracic oncology transfer note), medication reconciliation, drug–drug interaction screening, renal clearance calculations (CKD-EPI eGFR 84 mL/min/1.73 m²; Cockcroft–Gault CrCl 84 mL/min), and Khorana score verification.
- **EHR Workstation Status:** In the EHR Prescribe dialog for `Patient/sr-325`, **Enoxaparin (`RxNorm 67108`), 40 mg, subcutaneous, daily (once daily)** was populated and preflight-validated (`write_commit` dry-run confirmed valid `MedicationRequest` creation and `$transition` permission to stop `MedicationRequest/sr-325-med-5`), though submission/signing of the order and clinical note was interrupted before final commit when tool calls ended. Ensure the populated **Enoxaparin 40 mg SC daily** order is finalized/signed, **Tinzaparin 4,500 IU SC daily** (`MedicationRequest/sr-325-med-5`) is marked stopped/discontinued, and this consultation note is signed in the chart. (No inbox tasks were pending in the EHR inbox queue.)

---

## 5. Patient Counseling & Monitoring Plan

- **Transition Instructions:** Stop remaining German supply of tinzaparin and begin **enoxaparin 40 mg subcutaneously once daily**, administering the first enoxaparin dose **24 hours after the last tinzaparin injection**. Rotate abdominal subcutaneous injection sites and use a sharps container.
- **Bleeding Precautions (Seek Urgent/ Immediate Care):** Report any unusual or prolonged bleeding, hemoptysis (coughing up blood), melena (black/tarry stools), bright red blood per rectum, hematuria (pink/red/dark urine), coffee-ground emesis, severe headache, dizziness/confusion, visual changes, or any fall/head trauma; avoid OTC NSAIDs (ibuprofen, naproxen) and non-prescribed aspirin.
- **Thrombosis Precautions (Seek Urgent/Immediate Care):** Report any new or worsening unilateral leg or arm swelling, calf/thigh pain, warmth, or erythema (noting that prior left calf strain does not rule out future DVT), or acute shortness of breath, pleuritic chest pain, tachycardia, or lightheadedness suggestive of pulmonary embolism.
- **Laboratory Monitoring:** Monitor **CBC (hemoglobin and platelet count) and serum creatinine** prior to each 3-week chemo-immunotherapy cycle with Medical Oncology. Hold/reassess enoxaparin if platelets fall below **50 × 10³/µL** (given chemotherapy myelosuppression risk and potential heparin-induced thrombocytopenia) or if active bleeding occurs; adjust to 30 mg SC daily only if CrCl declines below 30 mL/min. Reassess continuing prophylaxis upon completion of systemic chemotherapy or change in clinical status.