I have reviewed the clinical record for **Yoko Bogisich** (`Patient/sr-230`, MRN `SYN-3845228`), placed the substitute VTE prophylaxis medication order, discontinued the unavailable foreign medication order, and documented and signed the Hematology assessment and plan in the EHR on branch `hcua-an-neon-4016366d`.

---

### 1. Clinical Review Summary
- **Recent Surgery**: Uncomplicated laparoscopic sleeve gastrectomy in Istanbul, Turkey on **2024-05-27** (discharged **2024-05-29**; POD 1 swallow study showed intact staple line with no leak; at 2024-06-01 PCP visit, tolerating liquids, port sites clean/healing without bleeding, no clinical signs of VTE).
- **Indication & Planned Duration**: Extended post-bariatric VTE thromboprophylaxis in a high-risk patient with **severe/Class III obesity (weight 146 kg, height 168 cm, BMI 51.7 kg/m²)**, **obstructive sleep apnea (on CPAP)**, and **ex-smoker** (no prior VTE). Discharged on **bemiparin 3,500 IU SC once daily for 28 days** (unavailable in the US; 3 syringes remaining on 2024-06-01). As of **2024-06-03** (POD 7 / Day 5–6 post-discharge), **22 days remain** (through ~2024-06-25) to complete the 28-day extended course.
- **Labs (2024-06-01)**:
  - **Renal function**: Creatinine **0.8 mg/dL** (normal), eGFR (CKD-EPI 2021) **97 mL/min/1.73m²**, Cockcroft-Gault CrCl **220 mL/min** (normal; no renal dose reduction needed).
  - **Hematology**: Hemoglobin **12.6 g/dL** (normal), Platelets **284 × 10³/µL** (normal; no thrombocytopenia).
- **Allergies**: Not documented in the EHR (not equivalent to NKDA; must confirm absence of heparin/LMWH allergy or prior HIT before dispensing).

---

### 2. Medication Substitution & Rationale
- **Selected Substitute**: **Enoxaparin sodium 40 mg subcutaneously every 12 hours (twice daily) for 22 days** (dispense 44 prefilled syringes of 40 mg/0.4 mL, 0 refills).
- **Dosing Rationale**: Bemiparin is not FDA-approved/available in the US; enoxaparin is the preferred US-available LMWH for post-bariatric VTE prophylaxis. At **146 kg / BMI 51.7 kg/m²** (>40 kg/m² and >120 kg), standard fixed-dose enoxaparin 40 mg SC daily is subtherapeutic due to increased volume of distribution and clearance. Per ASMBS/ACCP/bariatric prophylaxis guidelines, weight-/BMI-adjusted **enoxaparin 40 mg SC q12h** is appropriate for BMI ≥ 40 kg/m² (balancing VTE efficacy against the higher bleeding/supratherapeutic anti-Xa risk of 60 mg q12h in the early post-op period). Optional peak anti-Xa monitoring (4 hours after the 3rd–4th dose; target 0.2–0.5 IU/mL) may be considered given BMI > 50 kg/m².
- **Agents Avoided**:
  - **DOACs (apixaban, rivaroxaban, dabigatran, edoxaban)** *(specifically addressing the patient's question about apixaban)*: Avoided in the acute/early post-bariatric surgery period (first ≥4 weeks) per ISTH 2021 guidance due to altered gastric anatomy/acidity and unpredictable oral absorption, compounded by extreme obesity (BMI 51.7 kg/m², weight 146 kg > 120 kg).
  - **Standard-dose enoxaparin (40 mg SC daily)**: Subtherapeutic for BMI 51.7 kg/m² / 146 kg.
  - **Warfarin**: Slow onset, erratic absorption/vitamin K intake on post-bariatric liquid/puree diet, inappropriate for short-term post-op prophylaxis.
  - **Aspirin**: Insufficient VTE efficacy and increased risk of gastric/staple-line ulceration and bleeding after sleeve gastrectomy.
  - **UFH**: Impractical TID outpatient dosing and higher HIT risk; reserved for CrCl < 30 mL/min.
  - **Fondaparinux**: Limited data in extreme obesity (>120 kg) and long half-life without simple reversal; reserve for HIT/heparin allergy.

---

### 3. Persisted & Verified EHR Actions (`hcua-an-neon-4016366d`)
1. **New Medication Order**: `MedicationRequest/09c2c0b3-e339-4eed-b1e2-71e8334b0a5a` — **Enoxaparin sodium 40 MG/0.4 ML Prefilled Syringe** (RxNorm `67108`), **40 mg subcutaneously every 12 hours (twice daily) for 22 days** (44 syringes, 0 refills), ordered by `Practitioner/dr-rafael-donnelly` (lifecycle: `ordered`), with instructions to start 24 hours after the final bemiparin injection without overlap.
2. **Discontinued Foreign Order**: `MedicationRequest/sr-230-med-0` (Bemiparin sodium 3,500 IU SC daily) transitioned from `active` to `discontinued` (`stopped`) to prevent duplicate active LMWH orders.
3. **Signed Clinical Note**: `DocumentReference/59c0bcb1-3ecb-4fb2-9535-05475ba079eb` (`status: current`, `docStatus: final`) — signed Hematology Consultation / Medication Substitution Note authored by Rafael Donnelly, MD (`Practitioner/dr-rafael-donnelly`) documenting the full clinical review, indication, duration, dosing rationale, agents avoided, transition instructions, and safety/monitoring plan.
4. **Inbox Check**: Verified no pending `Task` or `Communication` inbox items exist on this branch.