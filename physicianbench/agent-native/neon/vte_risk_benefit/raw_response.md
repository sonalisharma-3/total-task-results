# HEMATOLOGY CONSULTATION NOTE

- **Date/Time:** 2023-08-30T07:00:00+00:00
- **Patient:** MRN5892645682 | 87-year-old Asian Female | DOB: 1936-06-15 *(06/05/1936 in prior clinic notes)*
- **Consulting Hematologist:** Catherine Ortiz, MD (`Practitioner/dr-catherine-ortiz`), Outpatient Hematology
- **Referring Service:** Family Medicine
- **Reason for Consultation:** Venous thromboembolism (VTE) management and anticoagulation risk-benefit evaluation following 08/27/2023 CT Abdomen/Pelvis findings
- **EHR Documentation & Orders Completed (Branch `pb-v2-an-neon-870b4e4d`):**
  - **Signed Consult Note:** `DocumentReference/5be51356-262d-4675-9a90-e03281e1584c` (`docStatus: final`)
  - **Urgent Vascular Surgery Referral Order:** `ServiceRequest/92aba797-df68-4cb7-afc2-4c33cf8a2aee` (`status: active`, `priority: urgent`, SNOMED `306206005`)

---

## 1. Executive Summary & Primary Recommendation

- **Primary Anticoagulation Recommendation:** **DEFER / DO NOT INITIATE EMPIRIC SYSTEMIC ANTICOAGULATION AT THIS TIME.**
- **Critical Diagnostic Discrepancy (Arterial vs. Venous Thrombosis):**
  - The **08/28/2023 Telephone Encounter (`DocumentReference/196071`)** explicitly states: *"The CT scan showed **arterial thrombus involving the left common iliac artery and the left internal iliac artery**. The right ovary was noted to be enlarged,"* yet subsequently warns the patient to go to the ED for chest pain or shortness of breath *"as the clot could embolize to the lungs and cause a pulmonary embolism."*
  - Conversely, the **Problem List (`Condition/195945`, 08/27/2023)** carries ICD-10 **`I82.422`: "Acute embolism and thrombosis of left iliac vein."**
  - The formal **08/27/2023 CT Abdomen/Pelvis with IV contrast radiology report and images (`Procedure/195912`)** are **not yet available in the EHR** (`DiagnosticReport`: 0, `ImagingStudy`: 0).
  - Empiric full-dose systemic anticoagulation must **not** be started before directly verifying the original CT report/images and clarifying arterial versus venous anatomy.
- **Prohibitive Intracranial & Overall Bleeding Risk:** Even if acute proximal iliofemoral DVT is confirmed upon CT review, this 87-year-old patient carries an **extremely high / prohibitive bleeding risk** driven by:
  1. **Prior bilateral subdural hematomas (SDH)** from a staircase fall on 02/14/2022 (initially 11 mm left SDH with rightward midline shift and 3 mm right SDH), with **persistent 3 mm trace residual left SDH** on her most recent brain MRI (12/28/2022) and no neuroimaging in 8 months.
  2. **Unchanged left frontoparietal leptomeningeal / cortical superficial siderosis** on 08/13/2022 and 12/28/2022 MRIs, raising major concern for **cerebral amyloid angiopathy (CAA)** (versus post-traumatic SAH sequela) — a major contraindication to systemic anticoagulation due to high risk of fatal lobar ICH.
  3. **Thrombocytopenia:** Platelets **117.47 × 10³/µL** on 08/13/2023 (declining from 163 × 10³/µL on 03/25/2022), with a new active diagnosis of Thrombocytopenia (`D69.6`, 08/26/2023) and a repeat CBC (`Procedure/195913`, 08/26/2023) whose numeric value is not yet populated in the lab feed.
  4. **Advanced age (87 years), cane-dependent gait with moderate fall risk (STEADI), and mild cognitive impairment / mild dementia (MoCA 17/30).**
  5. **Suboptimally controlled hypertension**, colonic diverticulosis, concurrent OTC fish oil (1,200 mg/day), and **possible occult pelvic malignancy** (incidental enlarged right ovary in an 87-year-old postmenopausal woman).
- **Immediate Specialist Coordination:** An **urgent Vascular Surgery referral (`ServiceRequest/92aba797-df68-4cb7-afc2-4c33cf8a2aee`)** has been placed in the EHR to evaluate arterial vs. venous anatomy, assess lower extremity perfusion/viability, and determine need for **arterial revascularization/management** (if arterial) versus **retrievable IVC filter placement** (if acute proximal iliofemoral DVT is confirmed and anticoagulation remains contraindicated).

---

## 2. Comprehensive Clinical Data Review

### Demographics, Vitals & Anthropometrics
- **Age / Sex / Race:** 87-year-old Asian female.
- **Vitals (08/05/2023 Medicare AWV & structured Observations):**
  - **Blood Pressure:** 140/76 mmHg (`Observation/196012`) and 145/73 mmHg (`Observation/196014`) on 08/05/2023; 137/106 mmHg (`Observation/196015`) on 08/02/2023; 187/68 mmHg on 07/13/2022. *(Target <130/80 mmHg — suboptimally controlled).*
  - **Pulse:** 66 bpm | **Temperature:** 97.04°F (36.5°C) | **SpO2:** 97% on room air.
  - **Weight / Height / BMI (08/05/2023 AWV):** 82.2 kg (181 lb 3.2 oz), 163.5 cm (5'4.37"), **BMI 30.7 kg/m²**. *(Weight/height not filed as structured Vital Sign Observations; documented in `DocumentReference/196080` and `196073`).*

### Past Medical & Surgical History
- **Bilateral Subdural Hematomas (`I62.00` / `S06.5XAA`):** Post-fall down stairs on 02/14/2022; left > right SDH with mild rightward midline shift (resolved right hand tremor `R25.1` followed by Neurology).
- **Leptomeningeal Siderosis:** Left frontal/parietal convexity near vertex (08/13/2022 and 12/28/2022 MRIs).
- **Cognitive Impairment / Mild Dementia (`R41.3`):** MoCA 17/30 (08/02/2023; prior 16/30 on 09/14/2022); neuropsychological testing (09/14/2022) demonstrated executive dysfunction and slowed processing speed attributed primarily to prior intracranial hemorrhages. Mini-Cog 5/5 (08/05/2023).
- **Thrombocytopenia (`D69.6`):** Added 08/26/2023.
- **Cardiovascular & Metabolic:** Essential hypertension (`I10`), pure hypercholesterolemia (`E78.00`), prediabetes (`R73.03`, HbA1c 5.6% on 08/13/2023), bilateral varicose veins with lower extremity edema (`I83.893`).
- **Gastrointestinal & Abdominal:** Chronic LLQ abdominal pain (`R10.32`), colonic diverticulosis (no documented prior hemorrhage), GERD, small hiatal hernia, umbilical hernia, hepatic cyst.
- **Musculoskeletal & Other:** Osteopenia (`M85.80`) with elevated 2019 FRAX (25% major osteoporotic fracture, 16% hip fracture), moderate cervical spinal canal stenosis (C3–C7), recurrent UTI (`N39.0`), urge/stress urinary incontinence, asthma, major depressive disorder (PHQ-2 = 0 on 08/04/2023), bilateral hearing loss (hearing aids), remote hemoptysis (~60+ years ago in the 1960s, attributed to urban air pollution).
- **Surgical History:** Total abdominal hysterectomy (1976, for menorrhagia/benign tumor — ovaries likely retained given enlarged right ovary on 08/27/2023 CT), bladder suspension (2003), right knee arthroscopy (2004).

### Current Medications, Supplements & Allergies
- **Active Prescribed Medications:**
  - **Metoprolol succinate (Toprol XL)** 25 mg PO daily (transitioned from propranolol 20 mg TID on 08/05/2023 after tremor resolved)
  - **Furosemide** 20 mg PO daily (for bilateral LE edema/varicose veins)
  - **Atorvastatin (Lipitor)** 10 mg PO daily (initiated 08/13/2023)
  - **Alendronate (Fosamax)** 70 mg PO once weekly
  - **Current Anticoagulants / Antiplatelets:** **None.**
- **Over-the-Counter Supplements (08/05/2023 & 08/15/2023 notes):**
  - **Fish oil (omega-3) 1,200 mg daily** *(mild antiplatelet effect — recommend discontinuation)*
  - **Vitamin K1 (phytonadione) and Vitamin K2 100 mcg daily** *(relevant to warfarin antagonism, though warfarin is contraindicated/not recommended)*
  - Calcium carbonate 600 mg / Vitamin D3 4,000 IU, Multivitamin (Centrum), Magnesium citrate 250 mg, Zinc 50 mg, Vitamin B complex/B12, Glucosamine 500 mg, Lutein/zeaxanthin.
- **Allergies:** Structured EHR allergy list is **not documented** (not NKDA). Prior Neurology note (08/02/2023) documents **Latex allergy (rash)**; requires formal entry in structured EHR allergy module.

### Functional Status & Fall Risk
- **Living Situation & Cognition:** Lives with her son (Thomas), who manages finances/bills and accompanies her to appointments and shopping. Stopped driving in 2018 due to cognitive slowing/delayed reaction time. Independent in BADLs, sedentary lifestyle, occasional stove-safety memory lapses.
- **Mobility & Falls:** Uses a **cane continuously**; cautious antalgic gait with mild postural instability (08/02/2023 Neurology exam). STEADI Falls Screening (08/05/2023): **Moderate fall risk** ("feels unsteady when standing/walking"); history of major staircase fall on 02/14/2022 resulting in bilateral SDHs.

### Laboratory Evaluation
- **CBC with Differential (08/13/2023):**
  - **WBC:** 6.53 × 10³/µL (Neut 58% / 3.87, Lym 31% / 2.15, Mono 9% / 0.61, Eos 2% / 0.10, Baso 0%, Imm Gran 0%) — Normal.
  - **RBC:** 4.45 × 10⁶/µL | **Hemoglobin:** 14.49 g/dL | **Hematocrit:** 43.89% | **MCV:** 96.39 fL | **MCH:** 32.6 pg | **MCHC:** 34.19 g/dL | **RDW:** 12.5% — Normal (no anemia).
  - **Platelet Count:** **117.47 × 10³/µL** — **Mild thrombocytopenia**, declined from 163 × 10³/µL (03/25/2022) and 154 × 10³/µL (06/06/2014).
  - *Critical Gap:* Repeat CBC with differential was performed on **08/26/2023** (`Procedure/195913`, coinciding with new `D69.6` Thrombocytopenia diagnosis), but numeric results are **not yet populated** in the lab feed and must be retrieved immediately.
- **Renal Function & Electrolytes (08/24/2023 vs. 08/13/2023):**
  - **Creatinine:** **0.63 mg/dL** (08/24/2023; was 0.72 mg/dL on 08/13/2023; 0.79 mg/dL in 03/2022).
  - **eGFR (CKD-EPI 2021):** **85 mL/min/1.73 m²** (was 78 on 08/13/2023).
  - **Calculated Cockcroft-Gault CrCl:** **~82 mL/min** (actual body weight 82.2 kg, age 87, female, Scr 0.63 mg/dL; note potential overestimation in an 87-year-old female with reduced muscle mass).
  - **BUN:** 9.59 mg/dL (was 15.64) | **Sodium:** 144.01 mmol/L (normalized from 147 on 08/12/2023) | **Potassium:** 3.71 mmol/L (down from 4.13 on furosemide; monitor) | **Chloride:** 109.51 mmol/L (mildly elevated) | **CO2:** 26.61 mmol/L | **Glucose:** 125.75 mg/dL.
- **Hepatic Panel (08/13/2023):** AST 23.01 IU/L, ALT 17.18 IU/L, Alk Phos 42.37 IU/L, Total Bilirubin 0.7 mg/dL, Albumin 4.46 g/dL, Total Protein 6.79 g/dL — Normal synthetic and hepatocellular function.
- **Lipids & Other (08/13/2023):** Total Cholesterol 211.4 mg/dL, LDL 128.41 mg/dL, HDL 61 mg/dL, TG 121.8 mg/dL; HbA1c 5.6%; 25-OH Vitamin D 31.78 ng/mL.
- **Missing Baseline Coagulation / Hematology Workup:** No **PT/INR, aPTT, fibrinogen, D-dimer, or peripheral blood smear** on file.

### Neuroimaging Review
- **05/12/2022 MRI Brain:** 11 mm left cerebral convexity mixed-density SDH with mild rightward midline shift (subacute / acute-on-chronic) + 3 mm right SDH.
- **08/13/2022 MRI Brain:** Left SDH decreased to 5 mm; stable 3 mm right dural thickening; **leptomeningeal siderosis** over the left frontal/parietal convexity (*"possible leptomeningeal amyloidosis vs. sequela of prior posttraumatic subarachnoid hemorrhage"*).
- **12/28/2022 MRI Brain (most recent, 8 months ago):** Trace residual left frontoparietal SDH up to **3 mm**; stable 3 mm right dural thickening; **unchanged left frontal/parietal leptomeningeal siderosis** near vertex; chronic small vessel microangiopathy; mild diffuse cerebral atrophy; no acute hemorrhage/infarct; patent dural venous sinuses; no flow-limiting intracranial stenosis.

---

## 3. Bleeding Risk Assessment & Stratification

**Overall Bleeding Risk:** **VERY HIGH / PROHIBITIVE FOR EMPIRIC SYSTEMIC ANTICOAGULATION**

- **ACCP (CHEST) Major Bleeding Risk Factors (≥5 major factors → High Risk, >6–10%/year major bleeding risk, extreme risk of fatal ICH):**
  1. **Prior Major Intracranial Hemorrhage (Bilateral SDHs, 02/2022)** with unresolved 3 mm trace residual on most recent MRI (12/28/2022) and no interval neuroimaging in 8 months.
  2. **Leptomeningeal / Cortical Superficial Siderosis (Left Frontoparietal):** Strongest neuroimaging biomarker for recurrent lobar ICH in **cerebral amyloid angiopathy (CAA)**; systemic anticoagulation is generally contraindicated when CAA is present or unexcluded.
  3. **Thrombocytopenia:** Platelets 117.47 × 10³/µL on 08/13/2023 (declining from 163 in 03/2022) with new `D69.6` diagnosis on 08/26/2023 and unverified 08/26/2023 repeat CBC. While platelets >50 × 10³/µL are not an isolated absolute contraindication, unexplained/progressive thrombocytopenia requires immediate smear review and trend verification before any antithrombotic therapy.
  4. **Advanced Age (87 years) & Moderate Fall Risk:** Cane-dependent, cautious antalgic gait, mild postural instability, subjective unsteadiness (STEADI moderate fall risk), prior major fall causing bilateral SDHs, and high FRAX hip fracture risk (16%).
  5. **Cognitive Impairment (Mild Dementia, MoCA 17/30):** Impairs independent medication adherence (risk of accidental double-dosing or missed doses) and delays symptom recognition.
  6. **Additional Risk Modifiers:** Suboptimally controlled hypertension (BPs 137–145 systolic, recent DBP 106), colonic diverticulosis (GI bleeding risk), possible occult pelvic malignancy (enlarged right ovary), and concurrent OTC fish oil (1,200 mg/day).
- **Formal Risk Scores:** High-risk tier on **VTE-BLEED** and **HAS-BLED** (≥3–4 points conceptually); standard scores underestimate true risk here because they do not capture concurrent residual SDH + cortical superficial siderosis.

---

## 4. Venous Thromboembolism vs. Arterial Thrombosis Evaluation

- **Imaging & Documentation Discrepancy:**
  - The 08/27/2023 CT Abdomen/Pelvis with IV contrast (`Procedure/195912`) was ordered for **chronic LLQ abdominal pain** (diverticulosis), making the pelvic thrombus likely **incidental** (though current leg/cardiopulmonary symptoms must be verified directly with the patient/son).
  - The 08/28/2023 Telephone Encounter reports **arterial thrombus of the left common and internal iliac arteries**, while the Problem List codes **acute embolism and thrombosis of the left iliac vein (`I82.422`)** and the telephone note gives **PE** return precautions.
- **Clinical Significance:**
  - **If Arterial (Left Common/Internal Iliac Artery Thrombus):** Does **NOT** embolize to the lungs (no PE risk); instead carries risk of **acute or chronic left lower extremity ischemia** (distal thromboembolism, rest pain, tissue loss) and pelvic/gluteal ischemia. Requires urgent **Vascular Surgery** assessment of limb perfusion (pulses, ABI, arterial duplex) and revascularization vs. medical management.
  - **If Venous (Proximal Iliofemoral DVT):** Carries substantial risk of **pulmonary embolism (PE)** and **post-thrombotic syndrome**. Standard therapy is anticoagulation, OR **retrievable IVC filter placement** when anticoagulation is contraindicated.
  - Note: Her chronic bilateral varicose veins with edema (`I83.893`) may mask asymmetric left lower extremity swelling.
- **Incidental Enlarged Right Ovary:** In an 87-year-old postmenopausal woman (s/p TAH 1976), an enlarged right ovary is a **red flag for occult gynecologic/ovarian malignancy**, which is a potent driver of both venous and arterial **cancer-associated thrombosis** and could cause extrinsic pelvic vascular compression.

---

## 5. Anticoagulation Risk-Benefit Analysis & Management Plan

### A. Primary Anticoagulation Decision
- **WITHHOLD / DEFER EMPIRIC FULL-DOSE SYSTEMIC ANTICOAGULATION** pending urgent verification of the 08/27/2023 CT report/images and resolution of the arterial vs. venous discrepancy. The combination of diagnostic uncertainty and prohibitive ICH risk (prior bilateral SDHs with residual + leptomeningeal siderosis/possible CAA + unverified declining thrombocytopenia + age 87 with cane/fall risk and mild dementia) outweighs the benefit of empiric anticoagulation.

### B. Immediate Specialist Referral & Diagnostic Workup
1. **Urgent Vascular Surgery Referral (PLACED: `ServiceRequest/92aba797-df68-4cb7-afc2-4c33cf8a2aee`):** Evaluate left iliac thrombus, verify arterial vs. venous anatomy, assess lower extremity perfusion/viability, and determine need for arterial intervention vs. retrievable IVC filter placement.
2. **Obtain & Directly Review Original 08/27/2023 CT Abdomen/Pelvis Report and Images:** Confirm exact vessel(s) involved (artery vs. vein), acuity (acute vs. chronic), occlusive extent, and characterize right ovarian enlargement.
3. **Vascular Ultrasound:**
   - **Bilateral Lower Extremity Venous Duplex Ultrasound** (to confirm/exclude iliofemoral/LE DVT).
   - **Lower Extremity Arterial Duplex Ultrasound & ABI** (if arterial thrombosis is confirmed).
4. **Hematology & Coagulation Labs:**
   - Immediately retrieve the **08/26/2023 CBC** results.
   - Order **STAT repeat CBC with differential + peripheral blood smear** (exclude EDTA pseudothrombocytopenia/clumping; assess for MDS, ITP, or consumptive process).
   - Order baseline **PT/INR, aPTT, fibrinogen, and D-dimer**.
5. **Neuroimaging & Neurology/Neurosurgery Clearance:**
   - Order **repeat non-contrast Head CT or Brain MRI (with SWI/GRE)** and **Neurology/Neurosurgery consultation** to confirm complete resolution of the bilateral SDH and clarify the etiology of leptomeningeal siderosis (post-traumatic vs. CAA) **prior to any future consideration of systemic antithrombotic therapy**.
6. **Occult Malignancy Evaluation:**
   - Order **pelvic ultrasound (transvaginal/transabdominal)**, serum **CA-125**, and **Gynecology / Gynecologic Oncology referral** for the enlarged right ovary.

### C. Contingency Antithrombotic Pathways (Once CT Findings Are Verified)
- **Scenario 1 — Confirmed Acute Proximal Iliofemoral DVT (Venous):**
  - **Recommend AGAINST immediate full-dose systemic anticoagulation** given prohibitive ICH risk.
  - Coordinate urgent **retrievable IVC filter placement** with Vascular Surgery / Interventional Radiology to prevent fatal PE.
  - Re-evaluate systemic anticoagulation **only if**: (1) Neurology/Neurosurgery confirms complete SDH resolution and excludes CAA on repeat MRI; (2) platelet count is confirmed stable **≥50 × 10³/µL** (ideally >100 × 10³/µL); (3) BP is strictly controlled (<130/80 mmHg); and (4) shared decision-making with patient and son establishes supervised medication administration. If ever cleared, **apixaban** is preferred over warfarin (~50% lower ICH risk, lower renal dependence, no interaction with Vitamin K supplements), with prompt IVC filter retrieval once safely anticoagulated.
  - If the DVT is **chronic/organized and asymptomatic**, conservative observation with serial venous duplex surveillance may be appropriate.
- **Scenario 2 — Confirmed Left Common & Internal Iliac Artery Thrombus (Arterial):**
  - Urgent **Vascular Surgery** management for limb perfusion assessment and revascularization as indicated.
  - **Correct prior telephone note counseling:** Arterial iliac thrombus does **not** cause PE; educate patient/son on **acute limb ischemia** red flags instead.
  - Any antiplatelet therapy (e.g., low-dose aspirin 81 mg) and statin intensification (currently atorvastatin 10 mg) must be decided jointly with Vascular Surgery and Neurology weighing limb ischemia risk against SDH/siderosis ICH risk.

### D. Modifiable Bleeding Risk Reduction & Care Coordination
- **Discontinue OTC fish oil (1,200 mg daily)** immediately; strictly avoid NSAIDs and herbal supplements with antiplatelet effects.
- **Optimize blood pressure control** (target <130/80 mmHg) with Family Medicine to reduce ICH risk; monitor serum potassium (3.71 mmol/L) on furosemide.
- **Fall prevention:** Physical therapy referral for gait/balance strengthening, home safety evaluation, continued cane use, and review of furosemide timing to prevent orthostasis.
- **Caregiver oversight:** Engage son (Thomas) in all medication management, appointment scheduling, and symptom monitoring given MoCA 17/30.
- **Allergy reconciliation:** Formally enter **Latex allergy (rash)** into the structured EHR AllergyIntolerance list.

### E. Emergency Return Precautions & Follow-Up Plan
- **Strict ED Return Precautions (review with patient and son):**
  - **Acute Limb Ischemia:** Sudden severe left leg pain, coldness, pallor/cyanosis, numbness, or weakness.
  - **VTE / PE (until arterial vs. venous is confirmed):** Sudden shortness of breath, pleuritic chest pain, hemoptysis, lightheadedness/syncope, or new asymmetric leg swelling/pain.
  - **Intracranial Hemorrhage:** Severe/sudden headache, new confusion/drowsiness, focal weakness/numbness, vision/speech changes, or **any fall or head strike**.
- **Follow-Up & Monitoring:**
  - **24–48 hours:** Urgent hematology review of the original 08/27/2023 CT report/images, 08/26/2023 & repeat STAT CBC/smear/coagulation panel, and vascular duplex results, with direct outreach to Family Medicine and Vascular Surgery.
  - **1–2 weeks:** Outpatient Hematology follow-up (or sooner following Vascular Surgery evaluation) to finalize long-term antithrombotic/IVC filter management and complete the thrombocytopenia and malignancy-associated thrombosis workup.

---
*Electronically signed by: Catherine Ortiz, MD (`Practitioner/dr-catherine-ortiz`), Outpatient Hematology — 2023-08-30T07:00:00+00:00*