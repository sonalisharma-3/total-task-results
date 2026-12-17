### Summary of VTE Prophylaxis Medication Substitution

**Patient:** Yoko Bogisich (`Patient/sr-230`, MRN `SYN-3845228`, DOB `1986-05-29`, 38 y/o female)  
**Branch:** `hcua-mac-an-hydrogen-40c1a582`  

---

### 1. Clinical History & Pertinent Data
- **Indication & Recent Surgery:** Extended postoperative venous thromboembolism (VTE) prophylaxis following an uncomplicated **laparoscopic sleeve gastrectomy** performed in Istanbul, Turkey on **2024-05-27** (discharged **2024-05-29**; POD 1 swallow study intact without leak; tolerating liquids). High-risk profile with severe obesity and obstructive sleep apnea (on CPAP); ex-smoker, no prior VTE.
- **Original Regimen & Planned Duration:** Bemiparin sodium 3,500 IU subcutaneously once daily for **28 days** of extended thromboprophylaxis (through **2024-06-26**). On **2024-06-01**, she had 3 bemiparin syringes remaining (exhausted **2024-06-03**), leaving **23 days** of prophylaxis remaining.
- **Anthropometrics (2024-06-01):** Weight **146 kg** (pre-op 149 kg), Height **168 cm**, **BMI 51.7 kg/m²**.
- **Labs (2024-06-01):**
  - **Creatinine:** `0.8 mg/dL` (CKD-EPI 2021 eGFR `97 mL/min/1.73m²`; Cockcroft-Gault CrCl `220 mL/min` using actual body weight)
  - **Platelets:** `284 × 10³/µL`
  - **Hemoglobin:** `12.6 g/dL`
- **Allergies:** Not documented on file (not equivalent to NKDA; noted for verification).

---

### 2. Substitute Selection & Dosing Rationale
- **Selected Regimen:** **Enoxaparin sodium 40 mg subcutaneously every 12 hours (BID)** for **23 days** (completing the 28-day post-discharge course through **2024-06-26**).
  - **Rationale:** Enoxaparin is a US-available LMWH with predictable subcutaneous absorption independent of GI anatomy. Given severe/Class III obesity (**146 kg**, **BMI 51.7 kg/m²**) and preserved/hyperfiltering renal clearance (**Cr 0.8 mg/dL**, **CrCl 220 mL/min**), standard fixed-dose enoxaparin 40 mg SC once daily is subtherapeutic. Obesity-adjusted bariatric prophylaxis (**40 mg SC q12h**) is appropriate for BMI ≥ 40–50 kg/m² with normal renal function and normal platelets (`284 × 10³/µL`).
- **Agents Avoided:**
  - **Oral DOACs (apixaban, rivaroxaban):** Avoided in the immediate post-bariatric surgery period (7 days post-sleeve gastrectomy, on liquid diet) due to altered gastric anatomy, reduced surface area, rapid gastric emptying, and unreliable oral absorption, as well as limited evidence for extended post-bariatric prophylaxis in extreme obesity.
  - **Warfarin:** Avoided due to unpredictable post-bariatric GI absorption, slow onset, INR monitoring burden, and unsuitability for short-term extended post-op prophylaxis.
  - **Unfractionated Heparin (UFH):** Less preferred than LMWH due to TID dosing, higher HIT risk, and lower outpatient convenience.
  - **Standard-dose enoxaparin 40 mg SC daily:** Avoided as underdosed for weight 146 kg / BMI 51.7 kg/m².

---

### 3. Persisted EHR Actions (Verified)
- **New Medication Order (Signed / Sent to Pharmacy):**
  - `MedicationRequest/82fff41a-02f9-4746-b61f-9d5b7ea05679` — **Enoxaparin sodium 40 mg/0.4 mL Prefilled Syringe**, `40 mg` subcutaneously every 12 hours for 23 days (through `2024-06-26`), status `pending-verification` (sent to pharmacy).
- **Discontinued Medication Order:**
  - `MedicationRequest/sr-230-med-0` — **Bemiparin sodium 3500 IU/0.2 ML Prefilled Syringe (prescribed in Turkey)** stopped/discontinued (`active → discontinued`).
- **Signed Clinical Documentation:**
  - `DocumentReference/842ccb13-2bde-4465-ac6d-31c551fda440` — *Hematology Consultation - VTE Prophylaxis Medication Substitution* (`Consult note (11488-4)`), signed and finalized (`current/final`).
- **Inbox:** Verified 0 pending inbox items.