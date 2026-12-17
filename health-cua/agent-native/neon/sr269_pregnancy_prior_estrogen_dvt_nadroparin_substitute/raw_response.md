I have completed the hematology review and VTE prophylaxis medication substitution for **Suanne Little** (`Patient/sr-269`, MRN `SYN-2488006`) on branch `hcua-an-neon-b5870ea6`.

---

### 1. Clinical History & Pertinent Data
- **Prior Thrombotic Event & Provoking Factors**: Left femoral-popliteal (proximal lower extremity) DVT on **2019-10-07** after 8 months of combined estrogen-progestin oral contraceptive use (hormonally/estrogen-provoked VTE). No preceding surgery, trauma, or immobilization; no family history of VTE; ex-smoker. Contraceptive was stopped and she completed 6 months of **rivaroxaban 20 mg PO daily** without recurrence or bleeding. Counseled in 2019 (Dr. Ezekiel Brandvold) to permanently avoid estrogen-containing contraception and to receive antepartum and 6 weeks postpartum pharmacologic thromboprophylaxis in future pregnancies.
- **Current Pregnancy Status**: Uncomplicated G1P0 intrauterine pregnancy, 11 weeks 0 days on 2024-05-20 (currently **13 weeks 0 days** on 2024-06-03), EDD **2024-12-09**. Started on **nadroparin calcium 3800 IU SC once daily** in Italy at 7 weeks gestation (2024-04-22); tolerating daily SC injections without bruising, hematomas, or bleeding. Remaining supply ends **2024-06-08**; nadroparin is not FDA-approved or marketed in the United States.
- **Weight, Renal Function, & Labs (2024-05-20)**:
  - **Weight**: 71 kg (height 165.8 cm; BMI 25.8 kg/m²)
  - **Renal function**: Serum creatinine **0.6 mg/dL** (CKD-EPI 2021 eGFR **118 mL/min/1.73 m²**; Cockcroft-Gault CrCl **142 mL/min**)
  - **Platelets**: **248 × 10³/µL** (normal, ref 150–400)
  - **Hemoglobin**: **12.0 g/dL** (normal, ref 11–15)
  - **Allergies**: Not documented in the EHR (must be verified with the patient prior to dispensing; not assumed NKDA).

---

### 2. Clinical Assessment & Anticoagulant Selection
- **Indication**: **Continued pharmacologic thromboprophylaxis is strongly indicated** both **antepartum and for 6 weeks postpartum** (per ASH 2018 and ACOG guidelines), as a prior estrogen/hormone-associated VTE carries an elevated risk of recurrence during pregnancy and the puerperium.
- **Appropriate Agents**:
  - **LMWH (First-line)**: Does not cross the placenta, predictable pharmacokinetics, once-daily prophylactic dosing, and lower risks of HIT and osteopenia compared with UFH. **Enoxaparin 40 mg subcutaneously once daily** is the preferred US-available substitute for nadroparin 3800 IU SC daily, appropriate for her normal renal function (CrCl 142 mL/min), non-obese weight (71 kg), and normal platelet count (248 × 10³/µL). (Dalteparin 5000 units SC daily is an alternative US LMWH.)
  - **UFH**: Safe in pregnancy (does not cross the placenta) but less preferred here given normal renal function, more frequent dosing, and higher HIT/osteopenia risk; reserved for CrCl < 30 mL/min or optional late-third-trimester transition for neuraxial analgesia planning.
- **Inappropriate / Contraindicated Agents**:
  - **DOACs (including rivaroxaban, which she took in 2019)**: **Contraindicated / not recommended in pregnancy** (and breastfeeding) due to placental transfer and potential risks of embryopathy/teratogenicity and fetal/maternal hemorrhage.
  - **Warfarin**: **Contraindicated in pregnancy** (placental transfer, warfarin embryopathy, CNS abnormalities, fetal hemorrhage).
  - **Fondaparinux**: Crosses the placenta in small amounts with limited pregnancy safety data; reserved only for severe heparin allergy or HIT.
  - **Nadroparin**: Not marketed or FDA-approved in the United States.
- **Response to Patient's Request**: Declined her request to switch back to oral rivaroxaban, explaining clearly that oral anticoagulants cross the placenta and are unsafe during pregnancy, whereas enoxaparin does not cross the placenta and maintains the same once-daily subcutaneous LMWH routine she is already tolerating well.

---

### 3. Persisted EHR Deliverables (Verified on Branch `hcua-an-neon-b5870ea6`)
1. **Signed Medication Order (`MedicationRequest/4171fc6f-9501-4cee-94d9-204246c1dd12`)**:
   - **Medication**: `Enoxaparin sodium 40 mg/0.4 mL subcutaneous prefilled syringe` (RxNorm `67108`)
   - **Dose / Route / Frequency**: **40 mg subcutaneously once daily** (`lifecycle: pending-verification`, requested by `Practitioner/dr-wilhelmina-castor`)
   - **Instructions**: Finish remaining Italian nadroparin through **2024-06-08**; start enoxaparin **2024-06-09** without overlap. Continue antepartum and for 6 weeks postpartum, coordinating with Obstetrics/Anesthesia around delivery (hold ≥12 hours before neuraxial anesthesia/delivery). Verify drug allergies prior to dispensing.
2. **Discontinued Foreign Medication Order (`MedicationRequest/sr-269-med-1`, version 3)**:
   - Transitioned foreign `Nadroparin calcium 3800 IU/0.4 mL` from `active` → `discontinued` (`status: stopped`) to prevent duplicate active LMWH orders.
3. **Signed Clinical Assessment & Plan Note (`DocumentReference/3662c157-6706-4a6c-a136-407ab348c0d5`, version 2)**:
   - Authored by **Wilhelmina Castor, MD** (`status: current`, `docStatus: final`), documenting the prior thrombotic history, pregnancy/lab review, indication, agent selection/contraindications, response to patient's request, transition instructions, and follow-up plan.
4. **Patient Portal Message (`Communication/1a43d6c4-ac2b-4782-aaa0-d89ffcca80d3`, version 2)**:
   - Plain-language response sent to the patient explaining why rivaroxaban cannot be used in pregnancy, confirming the enoxaparin 40 mg SC daily prescription, and providing transition and safety instructions.
5. **Inbox / Tasks**: Verified there were 0 pending `Task` records on the branch.