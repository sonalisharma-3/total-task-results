### VTE Prophylaxis Medication Substitution — Clinical Summary

#### 1. Clinical History & Objective Data (`Patient/sr-269`, MRN `SYN-2488006`)
- **Prior Thrombotic Event & Provoking Factors:** Left femoral-popliteal deep vein thrombosis (DVT) on `2019-10-07` (`Condition/sr-269-cond-0`), provoked by 8 months of combined estrogen-progestin oral contraceptive use (no preceding surgery, trauma, or immobilization; no family history of VTE). Treated with rivaroxaban 20 mg PO daily for 6 months (`MedicationRequest/sr-269-med-0`). Estrogen-containing contraception was permanently contraindicated, and prior Hematology consultation (`DocumentReference/sr-269-doc-0`, `2019-12-09`) advised antepartum and 6 weeks postpartum pharmacologic thromboprophylaxis in any future pregnancy.
- **Current Pregnancy Status:** 38-year-old female, G1P0 intrauterine pregnancy (`Condition/sr-269-cond-1`; 11 weeks 0 days on `2024-05-20`, ~13 weeks 0 days as of `2024-06-03`, EDD `2024-12-09`), uncomplicated (`DocumentReference/sr-269-doc-1`). Currently taking **nadroparin 3800 IU SC once daily** (`MedicationRequest/sr-269-med-1`), started at 7 weeks gestation in Italy; supply ends `2024-06-08` and nadroparin is not marketed in the US.
- **Weight, Renal Function, Platelets & Allergies (`2024-05-20`):**
  - **Weight:** `71 kg` (`Observation/sr-269-obs-0`; BMI `25.8 kg/m²`)
  - **Renal Function:** Serum creatinine `0.6 mg/dL` (`Observation/sr-269-obs-1`); CKD-EPI 2021 eGFR `118 mL/min/1.73 m²`; Cockcroft-Gault CrCl `142 mL/min`
  - **Platelets:** `248 × 10³/µL` (`Observation/sr-269-obs-2`)
  - **Hemoglobin:** `12.0 g/dL` (`Observation/sr-269-obs-3`)
  - **Allergies:** Not documented in chart (verify drug/heparin allergy status prior to dispensing; do not assume NKDA).

---

#### 2. Indication & Agent Evaluation
- **Indication:** Continued pharmacologic VTE prophylaxis is **indicated** throughout pregnancy and for **6 weeks postpartum** due to prior estrogen-associated DVT and the hypercoagulable state of pregnancy (per ASH/ACOG guidelines).
- **Appropriate Agents:** **Low-molecular-weight heparin (LMWH)** is first-line in pregnancy (does not cross the placenta, predictable pharmacokinetics, lower risk of HIT/osteoporosis than UFH). **Enoxaparin 40 mg subcutaneously once daily** is the standard US prophylactic LMWH regimen for a non-obese pregnant patient (`71 kg`) with normal renal function (`CrCl 142 mL/min`) and normal platelets (`248 × 10³/µL`), serving as the direct US substitute for nadroparin 3800 IU SC daily. (Dalteparin 5,000 units SC daily is an acceptable alternative LMWH.)
- **Inappropriate / Contraindicated Agents:**
  - **DOACs (rivaroxaban, apixaban, edoxaban, dabigatran):** Contraindicated in pregnancy (cross the placenta; risk of fetal toxicity and maternal/fetal hemorrhage).
  - **Warfarin:** Crosses the placenta and is teratogenic; avoided for routine VTE prophylaxis in pregnancy.
  - **Nadroparin:** Not FDA-approved or marketed in the United States.
  - **Fondaparinux / Aspirin:** Fondaparinux crosses the placenta in small amounts (reserved for severe heparin allergy/HIT); aspirin is insufficient for VTE prophylaxis in prior estrogen-associated DVT.

---

#### 3. Persisted EHR Deliverables (Branch `hcua-an-hydrogen-efab322c`)
- **Signed Medication Order (`MedicationRequest/3c6d80cc-4c7f-41f5-906d-4ff1fcb060c8`):**
  - **Medication:** Enoxaparin sodium 40 mg/0.4 mL subcutaneous prefilled syringe (RxNorm `854235`)
  - **Sig:** Inject **40 mg subcutaneously once daily** for antepartum VTE prophylaxis (30 syringes, 5 refills)
  - **Transition:** Complete remaining nadroparin 3800 IU SC daily doses through `2024-06-08`, then begin enoxaparin 40 mg SC once daily on `2024-06-09` (do not overlap).
  - **Status:** `ordered` (signed by `Practitioner/dr-wilhelmina-castor`).
- **Signed Clinical Assessment & Plan Note (`DocumentReference/ea8085a0-26d9-4928-9585-d6d15731caea`):**
  - **Title:** Hematology Consultation - VTE Prophylaxis Medication Substitution
  - **Status:** `current` / `docStatus: final` (signed by `Practitioner/dr-wilhelmina-castor`).
  - **Summary:** Documents prior estrogen-associated DVT, current pregnancy/labs, indication for antepartum + 6-week postpartum LMWH prophylaxis, why oral rivaroxaban cannot be resumed during pregnancy, enoxaparin 40 mg SC daily order and transition instructions, peripartum neuraxial planning in the third trimester, and bleeding/VTE return precautions.
- **Inbox Item:** No pending `Task` or `Communication` inbox items were present in the branch.