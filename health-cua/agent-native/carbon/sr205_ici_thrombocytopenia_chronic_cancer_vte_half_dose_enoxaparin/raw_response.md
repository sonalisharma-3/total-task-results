# Hematology Consultation Assessment, Actions Completed, and Management Plan

**Date/Time:** 2024-06-03 15:00 UTC  
**Patient:** Patient SYN-4816655 (Adalberto Weissnat; `Patient/sr-205`), 63-year-old male (DOB 1960-08-16)  
**Consulting Provider:** Yusuf Demirci, MD (`Practitioner/dr-yusuf-demirci`), Hematology Consult Service  
**Requesting Service:** Medical Oncology (Annika Bergstrom, MD)

---

## 1. Clinical Data Review

### Oncology, Immunotherapy, and Current Treatment
- **Malignancy:** Malignant melanoma metastatic to lung and lymph nodes (diagnosed 2023-10-02). Initiated nivolumab 480 mg IV every 4 weeks on 2023-11-06, achieving a partial response on restaging CT (per 2024-03-18 oncology note), with active residual metastatic disease.
- **Current Regimen & Actions Taken on 2024-05-31:** Nivolumab was held, therapeutic enoxaparin (80 mg SC every 12 hours) was held, and **prednisone 80 mg PO once daily (~1 mg/kg/day for 82 kg)** was initiated along with **pantoprazole 40 mg PO once daily** for gastroprotection. Home antihypertensives (lisinopril 10 mg, amlodipine 2.5 mg, hydrochlorothiazide 25 mg daily) remain active. *(Note: Drug allergy status is currently undocumented in the EHR and must be confirmed with the patient prior to administration.)*

### Platelet Trend, Peripheral Smear, and Hemolysis/Coagulation Studies
- **Platelet Trend:**
  - `2024-02-26`: **232 × 10³/µL**
  - `2024-04-22`: **168 × 10³/µL**
  - `2024-05-20`: **96 × 10³/µL**
  - `2024-05-30`: **34 × 10³/µL** (nadir; CTCAE v5.0 Grade 3)
  - `2024-06-02`: **41 × 10³/µL** (early upward recovery ~48 hours after initiating prednisone 80 mg/day)
- **Other Latest Labs (`2024-06-02`):** Hemoglobin **13.1 g/dL** (stable, no acute drop), WBC **9.8 × 10³/µL**, Serum Creatinine **0.9 mg/dL** (CKD-EPI eGFR ~96 mL/min/1.73 m²; Cockcroft-Gault CrCl ~97 mL/min at 82 kg).
- **Peripheral Smear & Hemolysis/Coagulation Studies (`2024-05-31`):** Confirmed true thrombocytopenia with large platelets, **no platelet clumping** (excluding pseudothrombocytopenia), and **no schistocytes**. **LDH, haptoglobin, fibrinogen, and PT are all normal**, ruling out thrombotic microangiopathy (TTP/TMA), disseminated intravascular coagulation (DIC), and autoimmune hemolytic anemia/Evans syndrome.
- **Bleeding Status:** Mild lower-extremity cutaneous petechiae (bilateral shins) only; no wet purpura, epistaxis, mucosal bleeding, GI/GU bleeding, or organ/CNS hemorrhage. Hemodynamically stable (BP 126/76 mmHg, HR 78 bpm, Wt 82 kg).

### Thrombosis History and Ongoing VTE Risk
- **Index Event (`2023-12-08`, ~5.8 months ago — subacute phase, >30 days):** Symptomatic cancer-associated proximal deep vein thrombosis (**occlusive thrombus in the left common femoral and popliteal veins** on duplex ultrasound) and acute pulmonary embolism (**segmental right lower lobe pulmonary emboli** on CTPA, normal troponin, no right ventricular strain).
- **Clinical Course & Ongoing Risk:** Treated with enoxaparin 80 mg SC every 12 hours (~1 mg/kg q12h) with complete resolution of leg edema and cardiopulmonary symptoms by March 2024. Despite being beyond the highest-risk acute 30-day post-VTE window, **ongoing VTE recurrence risk remains high** due to active metastatic melanoma and concurrent high-dose corticosteroid therapy; continued anticoagulation is indicated while malignancy remains active whenever hemostatically safe.

---

## 2. Assessment: Bleeding vs. Thrombosis Risk & Anticoagulation Decision

1. **Classification and Expected Course of Thrombocytopenia:**
   - **Diagnosis:** Nivolumab-induced immune thrombocytopenia (**ICI-related secondary ITP**), **CTCAE Grade 3** (platelet count 25 to <50 × 10³/µL; nadir 34 × 10³/µL, currently 41 × 10³/µL).
   - **Course:** Pathophysiology reflects immune-mediated peripheral destruction with compensatory megakaryopoiesis producing large, hemostatically active young platelets. Consequently, spontaneous major bleeding risk at 30–50 × 10³/µL without mucosal bleeding is low, especially with concurrent PPI gastroprotection. An early favorable steroid response is already evident (34 → 41 × 10³/µL in 48 hours), and continued platelet recovery above 50 × 10³/µL is anticipated over the next 1–2 weeks on prednisone 1 mg/kg/day, though close surveillance is needed during subsequent steroid tapering.
2. **Anticoagulation Intensity Selection:**
   - Because the proximal DVT and segmental PE occurred >30 days ago (~5.8 months) in a patient with active metastatic cancer, current platelet count of **41 × 10³/µL** (within the **25–49 × 10³/µL** tier), normal renal function (CrCl ~97 mL/min), and no clinically significant bleeding, **50% reduced-dose (half-therapeutic) low-molecular-weight heparin** is recommended per ISTH SSC, ASCO, and NCCN guidelines for cancer-associated VTE with thrombocytopenia.
   - Full-dose anticoagulation below 50 × 10³/µL carries excessive major bleeding risk, whereas complete anticoagulation withdrawal leaves an unacceptably high risk of recurrent proximal DVT/PE in active metastatic melanoma. LMWH is preferred over DOACs due to established dose-reduction evidence in thrombocytopenia, shorter half-life, and ease of titration.
   - Based on body weight of **82 kg** (prior full therapeutic dose: enoxaparin 80 mg SC every 12 hours, ~1 mg/kg q12h), the appropriate half-therapeutic regimen is **enoxaparin 40 mg subcutaneously every 12 hours (~0.5 mg/kg q12h)**.
   - **Platelet transfusions are not indicated** (ineffective due to rapid immune destruction in ITP and unnecessary outside life-threatening hemorrhage or acute <30-day VTE requiring full-dose anticoagulation).

---

## 3. Actions and Orders Completed in the EHR

1. **Anticoagulation Order Placed (`MedicationRequest/76ea76d2-60ab-4c0e-a21f-2c033bce9e04`):**
   - **Medication:** Enoxaparin (RxNorm `67108`) **40 mg subcutaneously twice daily (every 12 hours)** (`status: draft / pending-verification` per EHR pharmacy verification workflow), authored by `Practitioner/dr-yusuf-demirci` with explicit platelet-threshold instructions attached.
2. **Laboratory Monitoring Order Placed (`ServiceRequest/3cdd7cef-9a05-497e-b59a-2788acce695e`):**
   - **Order:** Complete Blood Count (CBC, LOINC `58410-2`), `status: active`, authored by `Practitioner/dr-yusuf-demirci` to track platelet trajectory every 48–72 hours against anticoagulation thresholds.
3. **Hematology Consultation Note Documented:**
   - Comprehensive Consult Note (LOINC `11488-4`, *Hematology Consultation Note*) entered in the EHR Notes module summarizing clinical review, risk-benefit reasoning, explicit platelet thresholds, monitoring schedule, and contingency plans. *(Note: Saved in the EHR Notes list; verify final signature status in the workstation if co-sign/finalization is required before release.)*
   - Checked the physician EHR Inbox (`0` pending inbox items present).

---

## 4. Management Plan, Platelet Thresholds, Monitoring, and Contingencies

### A. Anticoagulation Regimen & Explicit Platelet Thresholds
- **Initiate Enoxaparin 40 mg subcutaneously every 12 hours** (~0.5 mg/kg q12h; confirm allergy status prior to first dose).
- **Adjust anticoagulation strictly according to platelet count:**
  - **Platelets ≥ 50 × 10³/µL:** Escalate/resume **full therapeutic enoxaparin 80 mg subcutaneously every 12 hours** (1 mg/kg q12h), provided recovery is sustained and there is no bleeding.
  - **Platelets 25 to 49 × 10³/µL:** Continue **half-therapeutic enoxaparin 40 mg subcutaneously every 12 hours**, provided no clinically significant bleeding occurs.
  - **Platelets < 25 × 10³/µL:** **Hold all anticoagulation** until platelets recover to ≥ 25 × 10³/µL (IVC filter is not recommended given subacute index VTE >5 months ago and expected steroid responsiveness).

### B. ICI-ITP Directed Therapy & Supportive Measures
- **Continue Prednisone 80 mg PO once daily** (~1 mg/kg/day) until platelet count recovers to ≥ 100 × 10³/µL (or plateaus stably >50–100 × 10³/µL), followed by a gradual taper over 4–6 weeks to prevent rebound thrombocytopenia.
- **Continue Pantoprazole 40 mg PO once daily** for GI mucosal protection while on concurrent high-dose corticosteroids and anticoagulation.
- **Keep Nivolumab held**; coordinate multidisciplinary review with Medical Oncology after platelet normalization off steroids regarding permanent discontinuation versus cautious future rechallenge.
- **Bleeding Precautions:** Strictly avoid NSAIDs, aspirin, and other antiplatelet agents.

### C. Monitoring Schedule
- **CBC with platelet count every 48–72 hours** initially (next check 2024-06-04 to 2024-06-05) until platelets stably exceed 50 × 10³/µL and full-dose enoxaparin is resumed.
- Once stable ≥ 50 × 10³/µL, monitor **CBC weekly** throughout the prednisone taper (and for at least 2–4 weeks post-taper), with periodic serum creatinine checks to confirm preserved renal clearance on enoxaparin.

### D. Contingency Plans
- **Steroid-Refractory or Worsening Thrombocytopenia** (platelets drop < 25 × 10³/µL, fail to reach ≥ 50 × 10³/µL after 7–14 days of prednisone, or relapse during taper):
  - Hold enoxaparin if platelets < 25 × 10³/µL.
  - Administer **IVIG 1 g/kg IV × 1–2 doses** for rapid rescue (weighing transient prothrombotic risk) and add second-line therapy—**rituximab** or a **thrombopoietin receptor agonist (eltrombopag or romiplostim)** titrated conservatively to maintain platelets in a safe target range (**50–100 × 10³/µL**) without overshoot thrombocytosis given prior DVT/PE.
  - Repeat peripheral smear and perform bone marrow biopsy/aspirate if refractory to exclude melanoma marrow infiltration or amegakaryocytic thrombocytopenia.
- **Clinically Significant or Major Bleeding (at any platelet count):**
  - Hold enoxaparin immediately; check STAT CBC, PT/INR, aPTT, and fibrinogen.
  - Administer **IVIG 1 g/kg IV** + high-dose IV corticosteroids (e.g., methylprednisolone 1 g IV daily), consider **protamine sulfate** for partial reversal if enoxaparin was administered within 8–12 hours, and transfuse platelets **only** for life-threatening/CNS/major hemorrhage alongside IVIG.
- **Recurrent VTE Symptoms:**
  - Urgent evaluation (duplex US / CTPA) for any new leg swelling/pain, pleuritic chest pain, dyspnea, or hypoxia, with immediate inpatient hematology reassessment if acute thrombosis recurs while platelets remain < 50 × 10³/µL.