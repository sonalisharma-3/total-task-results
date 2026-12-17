### Thromboprophylaxis Review Before Myeloma Therapy — Summary

**Patient:** Ryan Carroll (`Patient/sr-289`, MRN `SYN-6468099`, DOB 1960-08-12, 63-year-old male)  
**Reviewing Attending:** Henrietta Osei-Lindgren, MD (`Practitioner/dr-henrietta-osei-lindgren`)  
**Date:** 2024-06-03  

---

#### 1. Key Clinical Findings
- **Myeloma & Planned Regimen (Cycle 1 starts 2024-06-05):** Newly diagnosed IgG kappa multiple myeloma (standard-risk cytogenetics, non-transplant candidate by preference). Planned **lenalidomide 25 mg PO daily days 1–21** of a 28-day cycle + **dexamethasone 40 mg PO once weekly** on days 1, 8, 15, and 22 (160 mg/cycle, low-dose dexamethasone), with daratumumab to be added after insurance approval and acyclovir 400 mg PO BID for HSV/VZV prophylaxis.
- **Anthropometrics (2024-05-30):** Weight **104 kg**, Height **175 cm** → **BMI = 34.0 kg/m²** (Class I obesity, BMI ≥ 30 kg/m²).
- **Laboratory Results (2024-05-30):** Creatinine **1.1 mg/dL**, reported eGFR (CKD-EPI 2021) **71 mL/min/1.73m²** (Cockcroft-Gault CrCl **101 mL/min** using actual body weight), Platelets **188 × 10³/µL**, Hemoglobin **11.2 g/dL**, Calcium **9.6 mg/dL**. No bleeding history and no separate antiplatelet indication. Baseline hepatic panel is not yet documented.
- **Critical Personal Thrombosis History (Scanned Outside Record — `DocumentReference/sr-289-doc-1`):** Cape Ann Regional Hospital discharge summary (2019-10-04) documents **acute deep vein thrombosis (DVT) of the right popliteal and posterior tibial veins** diagnosed by duplex ultrasound on 2019-09-29 following elective right total knee arthroplasty (2019-09-17), treated with therapeutic rivaroxaban for 3 months without recurrence. *(This corrects the 2024-05-30 fellow note stating no personal history of VTE.)*

---

#### 2. Validated Multiple Myeloma VTE Risk Assessment
- **IMPEDE VTE Score (Sanfilippo et al., NCCN-endorsed):**
  - IMiD (lenalidomide): **+4**
  - BMI ≥ 25 kg/m² (34.0 kg/m²): **+1**
  - Low-dose dexamethasone (≤ 160 mg/month; 40 mg weekly = 160 mg/cycle): **+2**
  - Prior VTE before myeloma diagnosis (2019 right popliteal/posterior tibial DVT): **+5**
  - Pelvic/hip/femur fracture (0), ESA (0), Asian/PI race (0), CVC/tunneled line (0), pre-existing baseline thromboprophylaxis (0)
  - **Total = 4 + 1 + 2 + 5 = 12 points → High risk (≥ 8 points).**
- **IMWG / NCCN Consensus Risk Model (Palumbo et al.):**
  - **2 individual risk factors:** Personal history of VTE (+1) and Obesity, BMI 34.0 kg/m² (+1), plus newly diagnosed active multiple myeloma starting lenalidomide + dexamethasone → **≥ 2 risk factors (High risk).**
- **SAVED Score (Li et al.):**
  - Prior VTE (**+3**) + standard/low-dose dexamethasone (**+1**) + recent surgery ≤90d (0) + Asian race (0) + age ≥80 (0) = **4 points → High risk (≥ 2 points).**

**Conclusion:** **Aspirin 81 mg daily is inadequate.** Prophylactic-dose anticoagulation is indicated.

---

#### 3. Actions Committed & Verified on Branch `hcua-an-neon-5d0b65e5`
1. **Discontinued Inadequate Aspirin Order:**
   - `MedicationRequest/sr-289-med-2` (*Aspirin 81 MG Delayed Release Oral Tablet daily*) transitioned from `active` → **`stopped` (`discontinued`)** (v3) to prevent unnecessary dual antithrombotic bleeding risk, as there is no other antiplatelet indication.
2. **Placed Signed Prophylactic Anticoagulation Order:**
   - `MedicationRequest/d6d1518a-477b-48ad-9cfc-882c31ca1dcf` — **Apixaban 2.5 mg PO twice daily** (RxNorm `1364430`, status: signed / `pending-verification`), to start concurrently with Cycle 1 lenalidomide-dexamethasone on 2024-06-05.
   - **Rationale:** NCCN-preferred oral DOAC for high-risk IMiD thromboprophylaxis; preserved renal function (Cr 1.1 mg/dL, eGFR 71 mL/min/1.73m², CrCl 101 mL/min), adequate platelets (188 × 10³/µL), no bleeding history, weight 104 kg (< 120 kg) and BMI 34.0 kg/m² (< 40 kg/m²) within ISTH guidance for standard DOAC dosing, and superior outpatient adherence over daily SC enoxaparin.
   - **Safety/Alert Review:** Discontinuing aspirin eliminated concurrent antiplatelet/anticoagulant bleeding risk; allergies are **not documented** in the EHR (not equivalent to NKDA — must be confirmed with the patient prior to dispensing); minor theoretical CYP3A4 induction with weekly dexamethasone is not clinically prohibitive.
3. **Signed Clinical Assessment & Plan Note:**
   - `DocumentReference/668386ad-967f-427c-b0b3-7476eea26c0b` — Attending Hematology Progress Note created and signed (`current/final`, v2), documenting the complete risk factor inventory and arithmetic, prophylaxis change and rationale, order alert review, and monitoring plan (2-week CBC and renal panel, baseline hepatic panel, platelet < 50 × 10³/µL or CrCl < 30 mL/min hold thresholds, VTE/bleeding education, and cycle-by-cycle reassessment).
4. **Inbox Check:** Verified 0 open `Task` or `Communication` records exist on this branch.