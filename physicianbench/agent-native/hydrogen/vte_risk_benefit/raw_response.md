# OUTPATIENT HEMATOLOGY CONSULTATION NOTE

**Date of Consultation:** 2023-08-30T07:00:00+00:00  
**Consulting Hematologist:** Catherine Ortiz, MD (`Practitioner/dr-catherine-ortiz`)  
**Referring Service:** Family Medicine  
**Patient:** `Patient/MRN5892645682` (87-year-old female; DOB: 1936-06-15)  
**EHR Documentation & Orders Completed on Branch `pb-v2-an-hydrogen-ee856e54`:**
- **Consultation Note:** `DocumentReference/37ffce93-0d7c-4e77-a231-e34d0435abc0` (status: `current`, `docStatus: final`, signed)
- **Vascular Surgery Referral Order:** `ServiceRequest/23c452f9-4129-4845-85a0-bef6c2284cf4` (status: `active`, priority: `urgent`, SNOMED `306196002` — Referral to Vascular Surgery)

---

## 1. Reason for Consultation
Family Medicine requested outpatient Hematology evaluation and anticoagulation decision-making guidance for venous thromboembolism (VTE) management following a 08/27/2023 CT Abdomen and Pelvis with IV contrast and a Problem List entry of **Acute embolism and thrombosis of left iliac vein** (`I82.422`), in the setting of prior bilateral subdural hematomas, mild thrombocytopenia, and advanced age.

---

## 2. Comprehensive Clinical Data Review

### Demographics, Functional Status & Allergies
- **Demographics:** 87-year-old Asian female (DOB 1936-06-15), height 1.635 m (5'4"), weight 82.2 kg (181.2 lb on 08/05/2023; 80.4 kg on 08/02/2023), BMI **31.1 kg/m²**.
- **Social & Functional Status:** Retired accountant/teacher; lives with her son (Thomas), who manages finances/appointments and accompanies her to visits. Independent in basic ADLs and still cooks (with two prior episodes of forgetting items on the stove). Stopped driving in 2018.
- **Mobility & Fall Risk:** Uses a **cane full-time**; exhibits a cautious antalgic gait with mild postural instability. On STEADI fall risk screening (08/05/2023), she reported no falls in the past 12 months (1 fall without injury noted on 03/19/2022; major staircase fall on 02/14/2022) but **feels unsteady when standing/walking**; she was assessed as **moderate fall risk**.
- **Cognitive Status:** Mild cognitive impairment bordering on mild dementia with predominantly dysexecutive features (MoCA **17/30** on 08/02/2023, previously 16/30 on 09/14/2022; Mini-Cog 5/5 on 08/05/2023), attributed to prior bilateral subdural hematomas, mild chronic small vessel ischemic disease, and possible obstructive sleep apnea/insomnia.
- **Allergies:** **Not documented** in the structured FHIR `AllergyIntolerance` record (not equivalent to NKDA). Notably, the 08/02/2023 Neurology note documents **Latex (rash)**.

### Pertinent Past Medical, Neurologic & Bleeding History
- **Bilateral Subdural Hematomas (SDH), L > R (`I62.00`, `S06.5XAA`):** Secondary to a fall down stairs on **02/14/2022**, complicated by post-SDH tremor (now resolved). Followed by Neurology.
  - *MRI Brain (05/12/2022):* 11 mm left cerebral convexity mixed-intensity SDH with mild rightward midline shift; 3 mm right cerebral convexity collection.
  - *MRI Brain w/ & w/o contrast (08/13/2022):* Left SDH decreased to 5 mm; stable 3 mm right dural thickening; **leptomeningeal siderosis** involving the left frontal and parietal convexity (differential: sequela of prior post-traumatic subarachnoid hemorrhage vs. leptomeningeal amyloidosis / cerebral amyloid angiopathy [CAA]).
  - *MRI Brain Stroke Protocol (12/28/2022):* Interval reduction of left SDH to **trace residual up to 3 mm** without midline shift or herniation; stable 3 mm smooth right dural thickening; **unchanged left frontoparietal leptomeningeal siderosis**; chronic small vessel microangiopathic change; mild diffuse cerebral volume loss; patent dural venous sinuses; no acute hemorrhage or infarct.
- **Thrombocytopenia (`D69.6`, onset 08/26/2023):** Mild thrombocytopenia (PLT **117.47 × 10³/µL** on 08/13/2023, down from 163 × 10³/µL on 03/25/2022).
- **Other Comorbidities:** Essential hypertension (`I10`), hyperlipidemia (`E78.00`), prediabetes (`R73.03`), osteopenia (`M85.80`; FRAX 25% major osteoporotic / 16% hip fracture risk in 2019), bilateral lower extremity varicose veins with edema (`I83.893`), chronic LLQ abdominal pain (`R10.32`), diverticulosis without hemorrhage, GERD/hiatal hernia, hepatic cyst, recurrent UTIs (`N39.0`), urge/stress incontinence, asthma, major depressive disorder (PHQ-2 = 0 on 08/04/2023), bilateral hearing loss (hearing aids), and prior total abdominal hysterectomy (1976).

### Current Medications & Supplements
- **Active Prescriptions:**
  - Atorvastatin 10 mg PO daily (initiated 08/13/2023)
  - Metoprolol succinate 25 mg PO daily (transitioned from propranolol on 08/05/2023 after tremor resolution)
  - Furosemide 20 mg PO daily
  - Alendronate 70 mg PO weekly
- **Supplements:** Calcium carbonate/Vitamin D3, Centrum multivitamin (with folic acid/iron), Magnesium 250 mg daily, Zinc 50 mg daily, Vitamin B complex/B12, Phytonadione (Vitamin K1) / Vitamin K2 100 mcg daily, Glucosamine, Lutein/zeaxanthin, **Fish oil 1,200 mg daily**.
- **Antithrombotic Status:** **Not currently taking any anticoagulant or antiplatelet agent.**

### Vitals & Laboratory Evaluation
- **Vitals (08/05/2023):** BP **140/76 mmHg** (recent readings: 187/68 on 07/13/2022; 132/111 on 08/02/2023; 139/80 and 142/72 on 08/05/2023; target <130/80), HR 66–73 bpm, RR 16, Temp 97.04 °F (36.5 °C), SpO2 94–97%.
- **CBC with Differential (08/13/2023):**
  - WBC: 6.53 × 10³/µL (Neut 58% / 3.87, Lymph 31% / 2.15, Mono 9% / 0.61, Eos 2% / 0.10, Baso 0%, Immature Grans 0%)
  - RBC: 4.45 × 10⁶/µL | Hemoglobin: **14.49 g/dL** | Hematocrit: **43.89%** | MCV: 96.39 fL | RDW: 12.5%
  - **Platelets: 117.47 × 10³/µL** (mild thrombocytopenia; previously 163 on 03/25/2022)
- **Renal Function / BMP (08/24/2023):**
  - Na 144.01 mmol/L | K 3.71 mmol/L | Cl 109.51 mmol/L | CO2 26.61 mmol/L
  - BUN 9.59 mg/dL | **Creatinine: 0.63 mg/dL** | **eGFR (CKD-EPI 2021): 85 mL/min/1.73m²** | Glucose: 125.75 mg/dL
  - *(Note: Cockcroft-Gault CrCl cannot be computed automatically in the lab profile without a linked weight observation, though manual weight from 08/05/2023 is 82.2 kg.)*
- **Hepatic & Metabolic Panel (08/13/2023):**
  - AST 23.01 IU/L | ALT 17.18 IU/L | Alk Phos 42.37 IU/L | Total Bilirubin 0.7 mg/dL | Albumin 4.46 g/dL
  - HbA1c 5.6% | Total Cholesterol 211.4 mg/dL | LDL 128.41 mg/dL | HDL 61 mg/dL | TG 121.8 mg/dL | 25-OH Vitamin D 31.78 ng/mL.
- **Missing Hematologic Studies:** No PT/INR, aPTT, fibrinogen, D-dimer, or peripheral blood smear on record.

### Recent Imaging & Critical Diagnostic Discrepancy
- **08/27/2023 CT Abdomen & Pelvis with IV Contrast (`Procedure/195912`):** Ordered for chronic LLQ abdominal pain. **The full radiology `DiagnosticReport` and DICOM `ImagingStudy` are not yet available in the EHR.**
- **Critical Chart Discrepancy:**
  1. The **Problem List** (`Condition/195945`, 08/27/2023) records **"Acute embolism and thrombosis of left iliac vein"** (`I82.422`).
  2. The **Telephone Encounter** (`DocumentReference/196071`, 08/28/2023) summarizes the CT as showing **"arterial thrombus involving the left common iliac artery and the left internal iliac artery"** and an **"enlarged right ovary,"** yet simultaneously gives **pulmonary embolism (PE) precautions** (which apply to *venous*, not arterial, thrombosis).

---

## 3. Bleeding Risk Assessment
The patient's bleeding risk with systemic anticoagulation is **EXTREMELY HIGH / PROHIBITIVE**:
1. **Prior Intracranial Hemorrhage & Leptomeningeal Siderosis:** History of bilateral SDHs (up to 11 mm on left with midline shift in 05/2022) with **trace 3 mm residual left SDH** and **persistent left frontoparietal leptomeningeal siderosis** on her most recent brain MRI (12/28/2022). Leptomeningeal siderosis may represent cerebral amyloid angiopathy (CAA), which carries an exceptionally high risk of catastrophic or fatal recurrent ICH under anticoagulation.
2. **Advanced Age (87 years):** Major independent predictor of major and fatal hemorrhage across all validated bleeding risk scores (HAS-BLED, VTE-BLEED, RIETE).
3. **Fall Risk & Cognitive Impairment:** Moderate fall risk on STEADI (unsteady gait, full-time cane use, cautious antalgic gait, prior staircase fall causing bilateral SDHs) combined with dysexecutive MCI/mild dementia (increasing risks of both head trauma and medication/dosing errors).
4. **Mild Thrombocytopenia:** Platelets **117.47 × 10³/µL** (down from 163), etiology not yet characterized (true thrombocytopenia vs. EDTA pseudothrombocytopenia). While >50 × 10³/µL is not an isolated absolute contraindication, it compounds hemorrhagic risk alongside prior ICH.
5. **Other Modifiable Risk Factors:** Suboptimally controlled hypertension (recent BPs 139–142/72–80, prior 132/111; goal <130/80), concurrent **fish oil 1,200 mg/day** (mild antiplatelet effect), and an **enlarged right ovary** raising concern for occult pelvic malignancy (which increases both thrombotic and bleeding risk).

---

## 4. Thrombosis Evaluation & Anticoagulation Risk-Benefit Analysis
- **Diagnostic Ambiguity Must Be Resolved Immediately:**
  - **If Arterial Thrombosis (Left Common & Internal Iliac Artery):** This represents peripheral arterial thromboembolism/atherothrombosis rather than VTE. It does **not** embolize to the lungs (no PE risk) but threatens **acute or chronic left lower extremity/pelvic ischemia**. Urgent **Vascular Surgery** evaluation is required for perfusion assessment and consideration of revascularization (embolectomy/stenting) versus medical therapy (antiplatelet + statin; systemic anticoagulation is generally not first-line unless cardioembolic).
  - **If Venous Thrombosis (Left Iliac Vein DVT):** Proximal iliofemoral DVT carries substantial risk of pulmonary embolism and post-thrombotic syndrome. However, **immediate full-dose systemic anticoagulation is contraindicated** at this time due to the prohibitive risk of recurrent intracranial hemorrhage (residual SDH, leptomeningeal siderosis, age 87, unsteady gait/falls, thrombocytopenia). In confirmed proximal DVT with an absolute or prohibitive contraindication to anticoagulation, **retrievable inferior vena cava (IVC) filter placement** (by Vascular Surgery / Interventional Radiology) is the guideline-directed temporizing intervention.
- **Potential Underlying Provoking Factor:** The **enlarged right ovary** noted on the 08/27/2023 CT in an 87-year-old woman (despite remote hysterectomy in 1976) warrants urgent evaluation for **occult pelvic/ovarian malignancy**, a potent prothrombotic driver.

---

## 5. Management Plan & Care Coordination

1. **Anticoagulation Decision:**
   - **HOLD / DO NOT INITIATE empiric systemic anticoagulation** at this time. The risk of catastrophic intracranial hemorrhage outweighs the benefit of empiric anticoagulation, particularly while the anatomic location of the thrombus (arterial vs. venous) remains unconfirmed.
2. **Urgent Vascular Surgery Referral (Placed: `ServiceRequest/23c452f9-4129-4845-85a0-bef6c2284cf4`):**
   - Direct review of the 08/27/2023 CT Abdomen/Pelvis images and report.
   - Clinical and hemodynamic assessment of left lower extremity perfusion (pedal pulses, ABI, motor/sensory exam).
   - Determine definitive vascular management: revascularization/antiplatelet strategy if arterial vs. **retrievable IVC filter placement** if proximal iliofemoral DVT is confirmed and anticoagulation remains contraindicated.
3. **Confirmatory Vascular Imaging & Report Retrieval:**
   - Obtain and review the official 08/27/2023 CT Abdomen/Pelvis radiology report immediately.
   - Order **bilateral lower extremity venous duplex ultrasound** (to definitively evaluate for iliofemoral/femoropopliteal DVT) and **arterial duplex / ABI** as guided by Vascular Surgery.
4. **Neurology / Neurosurgery Clearance:**
   - Obtain repeat **non-contrast CT Head** (or Brain MRI) and Neurology/Neurosurgery consultation to confirm complete resolution/stability of the bilateral SDHs and clarify the etiology of the **leptomeningeal siderosis** (rule out CAA) before any future consideration of anticoagulation or antiplatelet therapy.
5. **Hematology Laboratory Workup:**
   - Order **repeat CBC with differential and peripheral blood smear** (to confirm true thrombocytopenia vs. EDTA-dependent pseudothrombocytopenia).
   - Order **PT/INR, aPTT, fibrinogen, D-dimer, and reticulocyte count**.
6. **Gynecology / Malignancy Evaluation:**
   - Order **pelvic ultrasound** and **Gynecology referral** (with CA-125 if clinically indicated) to evaluate the enlarged right ovary.
7. **Medication & Fall-Risk Optimization:**
   - **Discontinue Fish Oil 1,200 mg daily** to eliminate unnecessary antiplatelet/bleeding effect.
   - Continue **Atorvastatin 10 mg daily** and **Metoprolol succinate 25 mg daily**; optimize blood pressure to **<130/80 mmHg**.
   - Reinforce **fall-prevention precautions** (consistent cane use, home safety, supervision).
8. **Follow-Up & Red-Flag Precautions:**
   - **Hematology Follow-Up:** In **1 week** (or sooner once the CT report, duplex ultrasound, and Vascular Surgery/Neurology recommendations are available) to reassess anticoagulation candidacy.
   - **Strict Emergency Department Precautions:** Instruct patient and her son to go to the ED immediately for:
     - *PE symptoms:* sudden shortness of breath, pleuritic chest pain, hemoptysis, syncope.
     - *Acute limb ischemia (6 Ps):* acute/worsening leg pain, pallor, pulselessness, paresthesias, paralysis, or coolness.
     - *ICH/bleeding symptoms:* new or severe headache, acute confusion, focal neurologic deficits, melena, or gross hematuria.