### Clinical Evaluation and Management Summary — Tamatha Huel (`Patient/sr-324`, MRN `SYN-9125014`)

#### 1. Record Review
- **Demographics & Obstetric History**: 28-year-old G1P0 (DOB `1996-03-29`), LMP `2023-10-04`, EDD `2024-07-10`, currently **34 weeks 5 days** gestation (as of `2024-06-03`).
  - **Current Weight**: **80 kg** (documented `2024-05-29` and confirmed `2024-06-01` home weight; pre-pregnancy weight `66 kg`, height `168 cm`, BMI `28.3`).
  - **Medications**: Prenatal multivitamin with 0.8 mg folic acid daily (`MedicationRequest/sr-324-med-0`), OTC diphenhydramine 25 mg PO QHS PRN (`MedicationRequest/sr-324-med-1`, ineffective).
  - **Allergies**: **Not documented** in the EHR (not equivalent to NKDA; must be verified and documented with the patient).
  - **Relevant History**: Mother had severe itching in the last weeks of both of her pregnancies. Ex-smoker; HBsAg negative, HCV Ab negative, HIV negative, Rubella immune; 26-week glucose challenge normal (`112 mg/dL`); Tdap given at 31w0d.
- **Urgent Care Examination (`2024-05-29`, 34w0d, `DocumentReference/sr-324-doc-2`)**:
  - 9 days of intense nocturnal pruritus involving the **palms and soles**, unresponsive to diphenhydramine 25 mg QHS. No jaundice, dark urine, pale stools, RUQ pain, sick contacts, or household itching.
  - Vitals: BP `116/72 mmHg`, HR `84 /min`, weight `80 kg`.
  - Skin exam: Erythematous urticarial papules and small plaques within the abdominal striae **sparing the periumbilical skin**, spreading to the upper thighs, with scattered excoriations. **No primary lesions on the palms or soles**, no vesicles or bullae, no burrows, finger webs and wrists clear, no jaundice.
- **Telephone Encounter (`2024-06-01`, `DocumentReference/sr-324-doc-4`)**:
  - Worsening generalized pruritus (sleeping 3–4 hours/night), rash unchanged, normal fetal movements, home BP `114/70 mmHg`, weight `80 kg`, no RUQ pain, headache, visual changes, contractions, bleeding, or fluid leakage.
- **Laboratory Review & Corrected/Retracted Report (`DocumentReference/sr-324-doc-3`, `2024-05-31`)**:
  - **Invalid / Retracted (`2024-05-29` Urgent Care specimen)**: Total bile acids `6 umol/L` (`Observation/sr-324-obs-7`), ALT `17 U/L` (`Observation/sr-324-obs-8`), and AST `21 U/L` (`Observation/sr-324-obs-9`) were **retracted** because the original tube was mislabeled at collection and belonged to another patient. (The `2024-06-01` RN telephone note had inadvertently referenced these retracted values.)
  - **Valid CBC (`2024-05-29`)**: Hemoglobin `11.6 g/dL`, Platelets `226 x10^3/uL` (normal).
  - **Valid / Recollected Results (`2024-05-31 08:10`, non-fasting)**:
    - **Total Bile Acids**: **46 umol/L** (ref `< 10 umol/L`) — **markedly elevated** (moderate/severe range `>= 40 umol/L`).
    - **ALT**: **104 U/L** (ref `7–33 U/L`) — **elevated** (`>3x ULN`).
    - **AST**: **81 U/L** (ref `10–35 U/L`) — **elevated** (`>2x ULN`).

---

#### 2. Differential Diagnosis
1. **Intrahepatic Cholestasis of Pregnancy (ICP) — Confirmed Primary Diagnosis** (`Condition/dd43b3da-bdce-4cdb-ac5a-07ff9c13b5bd`):
   - Supported by third-trimester nocturnal pruritus involving the palms and soles without primary palmar/plantar lesions, valid elevated serum total bile acids (`46 umol/L`), elevated transaminases (`ALT 104 U/L`, `AST 81 U/L`), positive maternal family history, and lack of response to diphenhydramine.
2. **Polymorphic Eruption of Pregnancy (PEP / PUPPP) — Concurrent Diagnosis** (`Condition/1b7e1867-e607-4563-973e-a9f6c68697de`):
   - Primigravida with classic erythematous urticarial papules and plaques within the abdominal striae sparing the periumbilical skin and spreading to the upper thighs. PUPPP alone does **not** explain elevated bile acids or transaminitis.
3. **Scabies — Unlikely / Clinically Ruled Out**:
   - No burrows, finger webs and wrists are clear, no sick contacts or household itching, and scabies does not cause elevated bile acids or LFTs.
4. **Pemphigoid Gestationis — Unlikely**:
   - Periumbilical skin is spared and no vesicles or bullae are present.
5. **Preeclampsia / HELLP Syndrome — Unlikely**:
   - Normotensive (`114–116/70–72 mmHg`), normal platelets (`226 x10^3/uL`), no RUQ pain, headache, or visual changes, and negative urine protein at 31 weeks.

---

#### 3. Treatment Plan & Committed EHR Orders (Branch `hcua-an-hydrogen-59095c80`)
All orders and documentation were committed and verified via `write_log`:

- **Medications (`MedicationRequest`)**:
  1. **Ursodiol 300 mg Oral Capsule** (`MedicationRequest/43447c7d-8bd5-42fc-af75-958ec61b25ab`): **300 mg PO three times daily** (`900 mg/day`).
     - *Dose calculation*: Target ICP dose `10–15 mg/kg/day` at `80 kg` = `800–1,200 mg/day`; `900 mg/day` = **`11.25 mg/kg/day`**.
  2. **Triamcinolone acetonide 0.1% Topical Cream** (`MedicationRequest/2cc54749-55e3-4d7b-8cb4-f55097685361`): Apply thin layer topically **twice daily** to affected areas on abdomen and thighs for PUPPP rash.
  3. **Cetirizine 10 mg Oral Tablet** (`MedicationRequest/e7d53ebc-7330-4a91-85e2-63c493fc2c1a`): **10 mg PO once daily as needed** for pruritus (replacing ineffective OTC diphenhydramine).
- **Laboratory, Surveillance, & Referral Orders (`ServiceRequest`)**:
  1. **Comprehensive Metabolic Panel (CMP, LOINC `24323-8`)** (`ServiceRequest/5ed46a0e-0f4f-4e11-8e9a-feee909af01a`): Repeat in 1 week to monitor ALT, AST, and Total Bilirubin.
  2. **Bile acids total (LOINC `14628-3`)** (`ServiceRequest/9e91a3df-c6cc-4bf8-b153-becf3a567cc0`): Repeat in 1 week to monitor response to Ursodiol and ensure levels do not reach `>= 100 umol/L`.
  3. **INR (LOINC `6301-6`)** (`ServiceRequest/d74303f0-a0c0-47fc-842e-ba644828850d`): Baseline coagulation check for cholestasis-associated vitamin K malabsorption.
  4. **Urgent Obstetrics / Maternal-Fetal Medicine Consultation** (`ServiceRequest/177a1214-b402-4f74-83cc-da6f7819d212`): Co-management for ICP (`bile acids 46 umol/L` at `34w5d`) and delivery timing planning (recommended `36 0/7 – 37 0/7` weeks for bile acids `40–99 umol/L` per SMFM/ACOG).
  5. **Antenatal Fetal Surveillance — Non-Stress Test (NST) twice weekly** (`ServiceRequest/4e0e8204-f7f6-4240-a9ca-345b87528fdb`): Starting immediately.
- **Signed Clinical Note (`DocumentReference`)**:
  - `DocumentReference/68e3ec71-f849-4aec-8b81-fab478eead4a` (version `2`, `status: "current"`, `docStatus: "final"`, signed by `Imogen Castellanos, MD`).