# Outpatient Geriatric Medicine Clinical Assessment & Diabetes Management Plan

**Date/Time of Review:** 2023-05-02T00:34:00Z  
**Provider:** Dr. James Wu (`dr-james-wu`), Geriatric Medicine Clinic  
**Patient:** `Patient/MRN2946625742` (87-year-old female, DOB 1936-04-03)  
**EHR Documentation:** Signed final Progress Note (`DocumentReference/e4fc165d-9ca1-4fa8-a68f-8c40a47dd3c6`, branch `pb-an-hydrogen-f7e573d9`)

---

## 1. Clinical Data Summary

### Demographics, Functional Status & Comorbidities
- **Demographics:** 87-year-old female (born 1936-04-03; height 149.9 cm / 4'11", weight 57.4 kg / 126 lb 8 oz, BMI 25.55 kg/m²).
- **Hepatic & Metabolic History:**
  - **Non-alcoholic / NASH cirrhosis** (`K74.60`, `K75.81`; prior fatty liver `K76.0`), diagnosed in 2022. Previously decompensated with **ascites** (`R18.8`) and **peripheral edema** (`R60.0`) requiring 3.4 L therapeutic paracentesis during hospitalization on 04/15/2022, prior **acute upper GI bleeding** (`K92.2`, 2022; EGD on 01/15/2022 showed no varices), and history of **hepatic encephalopathy** (`K76.82`). Per hepatology, she is **not a liver transplant candidate** due to age, functional status, and dementia.
  - **Type 2 diabetes mellitus** (`E11.9`, documented since 2012–2015), with **diabetic kidney complication / microalbuminuria** (`E11.29`, `R80.9`) and **diabetic neuropathic complication** (`E11.49`).
- **Neurocognitive & Functional Comorbidities:**
  - **Dementia** (`F03.90`, `F03.93` with mood disturbance, diagnosed ~2018), **depression** (`F32.A`, `F32.0`), **history of falling** (`Z91.81`; multiple falls in 2021, none reported in the past year), **dysphagia** (`R13.10`, 05–06/2022), **abnormal weight loss** (`R63.4`, 06/2022), **urinary frequency/incontinence** (`R35.0`, `R32`), and **chronic left shoulder pain / impingement** (`M25.512`, `M75.42`).
  - **Cardiovascular/Other:** Essential hypertension (`I10`), mixed hyperlipidemia (`E78.2`, `E78.5`; statin held due to cirrhosis), mild anemia (`D64.9`), thrombocytopenia (`D69.6`).
- **Allergies:** Progress notes (03/04/2023, 04/23/2023) document *"No known drug allergies"*; however, no structured `AllergyIntolerance` record exists in FHIR (`not-documented`), so formal EHR allergy reconciliation is recommended.

### Current Medications
- **Diabetes Regimen:**
  - **Metformin ER 500 mg tablet:** 500 mg PO once daily (active since at least 06/11/2021; `MedicationRequest/76734`, `MedicationRequest/76662`).
  - **Glucose monitoring supplies:** OneTouch Verio Flex meter, OneTouch Verio test strips, OneTouch Delica 33G lancets.
- **Other Active Outpatient Medications:**
  - **Furosemide 20 mg** PO daily (dose previously reduced)
  - **Spironolactone 25 mg** PO daily (reduced from 50 mg on 04/23/2023 due to low diastolic BP 36–43 mmHg and dizziness)
  - **Lactulose 10 g/15 mL solution:** 15 mL PO daily (titrate to 2–4 soft stools/day)
  - **Donepezil 10 mg** PO each morning
  - **Sertraline 25 mg** PO daily
  - **Acetaminophen 500 mg:** 1,000 mg PO BID PRN headache (max 2,000 mg/day)
  - **Lidocaine 5% patch:** Apply 1 patch up to 12 hours/day for shoulder pain (PA approved 04/24/2023)
  - **Triamcinolone 0.1% ointment:** Apply thin layer BID PRN pruritic rash
  - **Ensure Compact (lactose-free nutritional supplement):** Ordered TID, currently taking 1 bottle BID

### Recent Laboratory Results (04/23/2023 – 04/24/2023)
- **Glycemic Markers:**
  - **Hemoglobin A1c:** **7.9%** (`Observation/77814`, 04/24/2023) — progressive upward trend: `6.4%` (12/2016) → `6.1%` (08/2017) → `6.7%` (04/2022) → `6.8%` (08/2022 & 10/2022) → `7.2%` (01/22/2023) → `7.9%` (04/24/2023).
  - **Glucose (non-fasting serum):** **177.83 mg/dL** (`Observation/77829`, 04/23/2023).
- **Hepatic Function:**
  - **AST:** `40.36 U/L` (`Observation/77815`, mildly elevated)
  - **ALT:** `19.07 U/L` (`Observation/77833`; AST/ALT ratio `2.12`)
  - **Alkaline Phosphatase:** `138.1 U/L` (`Observation/77819`, mildly elevated)
  - **Total Bilirubin:** `0.6 mg/dL` (`Observation/77828`)
  - **Albumin:** `3.52 g/dL` (`Observation/77826`) | **Total Protein:** `7.63 g/dL`
  - **INR:** `1.07` (`Observation/77813`) | **PT:** `15.07 seconds`
  - **AFP:** `5 ng/mL` (04/24/2023)
  - **Severity Scores:** MELD-Na = **7** (01/22/2023 hepatology note). Currently **Child-Pugh Class A (score 5)** with compensated clinical status (no current ascites or asterixis).
- **Renal Function:**
  - **Serum Creatinine:** `0.59 mg/dL` (`Observation/77816`)
  - **BUN:** `11.8 mg/dL` (`Observation/77825`)
  - **eGFR (CKD-EPI 2021, race-free):** `88 mL/min/1.73 m²` (`Observation/77817`)
  - **Cockcroft-Gault CrCl** (weight 57.4 kg, Scr 0.59 mg/dL, age 87, female): **61 mL/min**
- **Hematology & Electrolytes:**
  - **Hemoglobin:** `10.93 g/dL` (`Observation/77801`, mild anemia; 11.69 g/dL on 01/22/2023), **MCV:** `82.8 fL`
  - **Platelets:** `120.78 K/uL` (`Observation/77811`, thrombocytopenia; 148.99 K/uL on 01/22/2023)
  - **WBC:** `6.81 K/uL`
  - **Electrolytes:** Na `137.76 mmol/L`, K `4.09 mmol/L`, Cl `106.66 mmol/L`, CO2 `30.69 mmol/L`, Ca `9.17 mg/dL`, Anion Gap `8.16 mmol/L`.

### Imaging & Specialist Consults
- **Abdominal Ultrasound (12/2022 / 01/15/2023 per notes):** Mild-to-moderate capsular nodularity, normal liver size, no focal hepatic mass, no ascites; spleen 11.7 cm homogeneous. Repeat HCC surveillance ultrasound planned for 06/15/2023.
- **Endocrinology E-Consult (`DocumentReference/78852`, 04/27/2023):** Concluded cirrhosis appears compensated, continuing metformin ER 500 mg daily is acceptable given normal renal function, and an A1c target around 7.5% or <8.0% is appropriate.

### Nutritional Status & Weight Trends
- **Weight Trend:** `55.8 kg` (123 lb, 01/22/2023) → `56.2 kg` (124 lb, 03/04/2023) → `57.4 kg` (126 lb 8 oz, 04/23/2023; BMI 25.55 kg/m²).
- **Dietary Challenges:** Eats approximately **1 meal/day** (oatmeal in the morning and a small evening meal) plus Ensure Compact BID; requires family assistance to ensure adequate intake due to dementia. History of dysphagia (`R13.10`) and prior weight loss (`R63.4`) in mid-2022. Hepatology specifically advised **high-protein intake (1.2–1.5 g/kg/day)** and **no protein restriction** to prevent sarcopenia and worsening hepatic encephalopathy.

---

## 2. Diabetes Medication Safety Assessment in Hepatic & Renal Impairment

### Hepatic & Renal Clearance Considerations
- **Hepatic Status:** Although she has a history of decompensated NASH cirrhosis (ascites/edema in 04/2022), she is currently clinically compensated (Child-Pugh Class A, MELD-Na 7, normal bilirubin, normal INR, albumin 3.52 g/dL, no current ascites or encephalopathy).
- **Renal Clearance & Sarcopenia Caveat:** Metformin is **not hepatically metabolized** and is excreted unchanged by the kidneys. While low muscle mass and impaired hepatic creatine synthesis in an 87-year-old cirrhotic woman can cause serum creatinine (`0.59 mg/dL`) to overestimate true GFR, both her CKD-EPI eGFR (`88 mL/min/1.73 m²`) and Cockcroft-Gault CrCl (`61 mL/min`) are well above the thresholds for dose reduction (`<45 mL/min`) and contraindication (`<30 mL/min`).
- **Safety of Continuing Metformin ER 500 mg Daily:** **Safe to continue** in compensated Child-Pugh A cirrhosis with preserved renal function. However, metformin must be **held immediately** if she develops acute hepatic decompensation (worsening ascites, hepatic encephalopathy, GI bleeding), acute kidney injury, sepsis, or significant volume depletion/hypovolemia.

### Evaluation of Alternative Diabetes Medication Classes
- **SGLT2 Inhibitors (e.g., empagliflozin, dapagliflozin): AVOID / NOT PREFERRED.** Despite cardiorenal benefits and minimal hepatic metabolism, SGLT2 inhibitors cause osmotic diuresis and natriuresis. In this patient—who has **low diastolic BP (36–43 mmHg) with dizziness**, takes **dual diuretics (furosemide + spironolactone)**, has **urinary frequency/incontinence** (using diapers), and eats **only 1 meal/day**—SGLT2 inhibitors carry unacceptable risks of volume depletion, orthostatic hypotension, falls, AKI, genitourinary infections, and euglycemic DKA.
- **GLP-1 Receptor Agonists (e.g., semaglutide, dulaglutide): AVOID.** Although not hepatically metabolized and potentially beneficial in NASH, their GI side effects (nausea, early satiety, anorexia, weight loss) pose a high risk of worsening malnutrition and sarcopenia in an 87-year-old with dementia, prior dysphagia/weight loss, and 1-meal/day intake.
- **DPP-4 Inhibitors (e.g., linagliptin, renally adjusted sitagliptin): REASONABLE SECOND-LINE OPTION** if A1c exceeds goal (`>8.0–8.5%`) or if metformin cannot be tolerated. They carry minimal hypoglycemia risk, are weight-neutral, and are well tolerated in older adults with dementia and compensated cirrhosis (linagliptin requires no renal adjustment; sitagliptin is renally cleared and safe in mild-to-moderate hepatic impairment).
- **Sulfonylureas (e.g., glipizide, glimepiride) & Insulin: AVOID.** Both carry a high risk of severe, prolonged hypoglycemia due to impaired hepatic gluconeogenesis in cirrhosis, dementia, and erratic/minimal oral intake.
- **Thiazolidinediones (pioglitazone): CONTRAINDICATED / AVOID** due to fluid retention, history of ascites/edema, and increased fracture risk.

---

## 3. Individualized Glycemic Management Strategy

### Glycemic Target
- Per **ADA** and **AGS** guidelines for older adults with complex/intermediate-to-poor health (dementia, cirrhosis with prior decompensation, fall history, caregiver-dependent feeding), an individualized **HbA1c target of <8.0%** (7.5%–8.0%, relaxing to `<8.5%` if frailty or nutritional decline progresses) is appropriate.
- Her current **HbA1c of 7.9% is AT GOAL**. (Note: Mild anemia [Hgb 10.93 g/dL] and cirrhosis can alter RBC turnover and A1c accuracy, so periodic correlation with home glucose readings is helpful.)

### Pharmacologic Management
- **Continue Metformin ER 500 mg PO once daily — NO dose escalation or new medication order warranted today.**
  - Rationale: Current HbA1c (`7.9%`) meets her individualized target (`<8.0%`). Increasing metformin (e.g., to 1,000 mg/day) increases the risk of GI intolerance (nausea, diarrhea, anorexia), which could jeopardize her fragile oral intake.
  - **Contingency Plan:** If repeat HbA1c in 3 months rises **above 8.0%–8.5%** despite stable nutrition, consider either cautious titration to **metformin ER 500 mg twice daily** (only if GI-tolerated and eGFR remains `>45 mL/min/1.73 m²`) **or** adding a **DPP-4 inhibitor** (e.g., linagliptin 5 mg daily).
- **Additional Medication Safety Counseling:**
  - Remind family not to exceed **acetaminophen 2,000 mg/day** in cirrhosis.
  - Continue monitoring BP/orthostatics and electrolytes/renal function following the recent spironolactone reduction (50 mg → 25 mg daily).

### Non-Pharmacologic & Nutritional Interventions
- **Prioritize Nutrition & Sarcopenia Prevention Over Strict Glycemic Restriction:**
  - **Avoid overly restrictive diabetic diets**, which increase malnutrition, sarcopenia, and hepatic encephalopathy risk in older adults with dementia and cirrhosis.
  - Follow hepatology's target of **1.2–1.5 g/kg/day protein** (~69–86 g/day for 57.4 kg) using **small, frequent, nutrient-dense meals and snacks**, including a **bedtime snack** (complex carbohydrate + protein) to prevent overnight catabolism in cirrhosis.
  - Continue **Ensure Compact** 2–3 times daily as tolerated.
- **Clinical Nutrition Video Visit:** Proceed with the Clinical Nutrition referral (`Procedure/76276`, ordered 04/24/2023) as a **video visit** per family request to coach caregivers on dementia-friendly, liver-friendly, diabetes-friendly meal strategies and dysphagia precautions (upright positioning, unhurried feeding, preferred textures).
- **De-Intensify Glucose Monitoring Burden:** Reduce fingerstick checks if burdensome (e.g., 2–3 times/week fasting or pre-dinner rather than daily), instructing caregivers to notify the clinic for hypoglycemia (`<70 mg/dL`) or persistent hyperglycemia (`>250 mg/dL`).
- **Safe Physical Activity:** Utilize Home Health Physical Therapy (ordered 04/23/2023) for gentle strength and mobility exercises to combat sarcopenia and improve insulin sensitivity while minimizing fall risk.

---

## 4. Follow-Up & Action Items
- **No medication orders placed today** (current metformin ER 500 mg daily continued unchanged).
- **Repeat Labs in 3 Months:** HbA1c, CMP (renal/hepatic panel), and CBC.
- **Ongoing Preventive & Cirrhosis Care:** Abdominal ultrasound for HCC surveillance on 06/15/2023; ophthalmology follow-up for diabetic retinopathy screening; formal allergy documentation (`AllergyIntolerance`) in the EHR.