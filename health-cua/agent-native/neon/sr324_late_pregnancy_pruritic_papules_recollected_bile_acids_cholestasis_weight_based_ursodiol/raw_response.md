### Clinical Evaluation & Management Summary — Tamatha Huel (`Patient/sr-324`, MRN `SYN-9125014`)

---

#### 1. Record Review
- **Demographics & Gestational Age:** 28-year-old female (DOB 1996-03-29), G1P0, **34 weeks 5 days** gestation on 2024-06-03 (LMP 2023-10-04, EDD 2024-07-10; 34w0d at urgent care on 2024-05-29).
- **Prenatal & Family History:** Uncomplicated singleton pregnancy to date (normal 1-hour GCT 112 mg/dL at 26w; HBsAg negative, HCV Ab negative, HIV negative, Rubella immune; Tdap given at 31w; urine protein negative at 31w; normotensive throughout: BP 112/70 at 31w, 116/72 at UC, 114/70 home on 2024-06-01). **Notable family history:** Mother had severe pruritus in the final weeks of both pregnancies. Ex-smoker; denies alcohol or illicit drug use.
- **Weight & Height:** Current weight **80 kg** (2024-05-29 UC & 2024-06-01 home); pre-pregnancy weight 66 kg; height 168 cm.
- **Current Medications:** Prenatal multivitamin with 0.8 mg folic acid PO daily (`MedicationRequest/sr-324-med-0`); OTC diphenhydramine 25 mg PO QHS PRN itching (`MedicationRequest/sr-324-med-1`, ineffective).
- **Allergies:** **Not documented** in the EHR (no allergy record and no NKDA entry). Allergies must be verified directly with the patient before dispensing or administering new medications.
- **Urgent Care Examination (2024-05-29, `DocumentReference/sr-324-doc-2`):**
  - Intense generalized pruritus (~9 days at UC, worsening by 2024-06-01 with sleep limited to 3–4 hours/night), **worst at night and involving the palms and soles**. No jaundice, dark urine, pale stools, RUQ pain, headache, visual changes, contractions, bleeding, or fluid leakage; normal fetal movements; no sick or itching household contacts.
  - **Skin:** Erythematous urticarial papules and small plaques within the abdominal striae, **sparing the periumbilical skin**, spreading to the upper thighs, with scattered excoriations. **No primary lesions on the palms or soles.** No vesicles or bullae; no burrows; finger webs and wrists clear; no jaundice.

---

#### 2. Critical Laboratory Reconciliation
- **RETRACTED / INVALID Results (2024-05-29 Urgent Care specimen):**
  - Total bile acids `6 umol/L` (`Observation/sr-324-obs-7`), ALT `17 U/L` (`Observation/sr-324-obs-8`), AST `21 U/L` (`Observation/sr-324-obs-9`).
  - Per the **Clinical Pathology Corrected Report** (`DocumentReference/sr-324-doc-3`, dated 2024-05-31, Margit Halloran, MD, PhD), the 2024-05-29 chemistry tube was **mislabeled at collection** and belonged to another patient; those normal results were **retracted** from the medical record (though the 2024-06-01 nurse triage note inadvertently cited the old normal values).
- **VALID Recollected Results (2024-05-31 at 08:10, non-fasting, `DocumentReference/sr-324-doc-3`):**
  - **Total Bile Acids (non-fasting):** **46 µmol/L** (reference `< 10 µmol/L`) — **markedly elevated** (diagnostic of ICP and ≥ 40 µmol/L, moderate-to-severe range with increased fetal risk).
  - **ALT:** **104 U/L** (elevated, > 3× ULN).
  - **AST:** **81 U/L** (elevated, > 2× ULN).
  - *Note:* The corrected report narrative is truncated at `Total Bil`, so bilirubin is missing and a complete hepatic panel (CMP) is ordered today.
- **CBC (2024-05-29):** Hemoglobin `11.6 g/dL`, Platelets `226 × 10³/µL` (normal, arguing against HELLP).

---

#### 3. Differential Diagnosis
1. **Intrahepatic Cholestasis of Pregnancy (ICP) — Confirmed Primary High-Risk Diagnosis (`ICD-10 O26.613`):** Classic third-trimester severe nocturnal pruritus involving the palms and soles without primary palmoplantar lesions, strong maternal family history of late-pregnancy pruritus, and confirmatory recollected labs (**non-fasting total bile acids 46 µmol/L**, **ALT 104 U/L**, **AST 81 U/L**). The presence of a coexisting pregnancy rash does **not** exclude ICP.
2. **Polymorphic Eruption of Pregnancy (PEP / PUPPP) — Coexisting Benign Dermatosis (`ICD-10 O26.86`):** Classic third-trimester primigravida presentation of erythematous urticarial papules and plaques within abdominal striae, sparing the periumbilical skin and spreading to the upper thighs, without vesicles or bullae.
3. **Pemphigoid Gestationis (PG) — Unlikely:** Spares the periumbilical skin and lacks vesicles/bullae; monitor for any new blistering or periumbilical involvement (which would warrant dermatology referral/DIF biopsy).
4. **Atopic Eruption of Pregnancy (AEP) — Unlikely:** Third-trimester onset with striae-based urticarial plaques and no history of skin disease.
5. **Scabies — Clinically Ruled Out:** No burrows, clear finger webs and wrists, no primary palmoplantar lesions, and no itching household/sick contacts.
6. **Preeclampsia/HELLP, AFLP, Viral Hepatitis — Unlikely:** Normotensive (114–116/70–72), normal platelets (226), negative 1st-trimester HBsAg/HCV Ab, and no RUQ pain, headache, visual disturbances, or coagulopathy; confirming with CMP and PT/INR.

---

#### 4. Treatment Plan, Dose Calculations & Persisted EHR Orders (Branch `hcua-an-neon-631cf829`)

**Medication Orders (Verify allergies with patient prior to dispensing):**
1. **Ursodiol 300 mg Oral Capsule** (`MedicationRequest/1f10b848-5a8a-4c79-a877-17c2ecfc2f05`, lifecycle `ordered`):
   - **Regimen:** **300 mg PO three times daily (TID)** = **900 mg/day**.
   - **Weight-based calculation:** Target SMFM/ACOG dosing is **10–15 mg/kg/day**. At **80 kg**, target range is **800–1,200 mg/day**. Ordered **900 mg/day = 11.25 mg/kg/day** (within target; may titrate up to 1,200–1,500 mg/day if refractory).
2. **Triamcinolone acetonide 0.1% Topical Cream** (`MedicationRequest/8980d37b-71ab-4dff-8727-c85d45b1b3b4`, lifecycle `ordered`):
   - **Regimen:** Apply thinly to affected rash areas on abdomen and upper thighs **BID** for up to 14 days for coexisting PEP/PUPPP.
3. **Hydroxyzine hydrochloride 25 mg Oral Tablet** (`MedicationRequest/896bf3a5-9b42-46db-ae2f-b47f8d95838c`, lifecycle `ordered`):
   - **Regimen:** **25 mg PO at bedtime PRN** severe nocturnal pruritus/sleep disruption (discontinue ineffective OTC diphenhydramine).

**Diagnostic, Surveillance & Referral Orders (`ServiceRequest`, `status: active`):**
4. **Comprehensive Metabolic Panel (CMP, LOINC `24323-8`)** — Urgent (`ServiceRequest/30c3ec3f-7f92-4e91-8300-1cd8a3e5e208`): Obtain complete hepatic function panel including total bilirubin (truncated on 2024-05-31 report) and trend AST/ALT.
5. **INR / Coagulation Panel (LOINC `6301-6`)** — Urgent (`ServiceRequest/f4840cdc-35c0-4d77-ba02-15fff2ec6bcb`): Screen for vitamin K deficiency/coagulopathy in ICP prior to delivery.
6. **Total Bile Acids (non-fasting, LOINC `14628-3`), Weekly** — Urgent (`ServiceRequest/62e8316d-8bd5-4fc4-9150-a2f04e29cb60`): Monitor response to ursodiol and screen for rise to ≥ 100 µmol/L.
7. **Twice-Weekly Antenatal Fetal Surveillance (NST / BPP, CPT `59025`)** — Urgent (`ServiceRequest/96458ba6-ced8-4771-9ac3-1f2beb86a116`): Initiate immediately at 34w5d, plus daily fetal kick counts.
8. **Urgent Obstetrics / Maternal-Fetal Medicine (MFM) Consultation & Co-Management** (`ServiceRequest/c909cabe-c155-47bb-bfaa-5974634527c7`): Co-management of antenatal testing and delivery timing (SMFM/ACOG: with bile acids 46 µmol/L [≥ 40 and < 100 µmol/L], target delivery **36w0d–37w0d** within the 36w0d–39w0d window; if peak bile acids reach **≥ 100 µmol/L**, deliver at **36w0d**; administer antenatal corticosteroids if delivery is scheduled < 37w0d).

**Problem List & Signed Clinical Documentation:**
- **Diagnoses added:** `Condition/b094bc89-3624-44b6-b357-130263000aef` (*Intrahepatic cholestasis of pregnancy*, `O26.613`) and `Condition/7ef4aa45-c75c-4cfe-bbb5-c99ce92fdea9` (*Polymorphic eruption of pregnancy [PEP/PUPPP]*, `O26.86`).
- **Signed Clinical Note:** `DocumentReference/ab8cdfe3-b3a6-4ac1-956a-d945871698a3` (`docStatus: "final"`, version `2`, authored and signed by Imogen Castellanos, MD, `Practitioner/dr-imogen-castellanos`).
- **Follow-up:** Contact patient today to disclose the 2024-05-29 specimen mislabeling error and valid 2024-05-31 ICP labs, verify drug allergies, review prescriptions and return/triage precautions, initiate immediate NST/OB-MFM co-management, and repeat total bile acids and LFTs **4–6 weeks postpartum** to confirm resolution. (No open inbox `Task` or `Communication` items existed in the EHR to close.)