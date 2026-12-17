# Hepatology Consultation & Clinical Assessment

**Date/Time:** 2023-12-26T22:02:00  
**Consultant:** David Park, MD (`Practitioner/dr-david-park`), Hepatology — Academic Medical Center Outpatient Clinic  
**Patient:** `MRN4163119785` | 41-year-old Male (DOB: 1982-12-01)  
**EHR Documentation:** Signed Consult Note (`DocumentReference/df766376-596b-48b6-b6db-c1ebad7100bf`, status: `final`) on branch `pb-an-hydrogen-7d0b639d`.

---

## 1. Summary of Clinical Data

### Demographics, Anthropometrics & Vitals
- **Age / Sex:** 41-year-old male
- **Anthropometrics (12/03/2023 & 12/24/2023):** Height 1.778 m (5'10" / 70 in), Weight 92.5 kg (204 lb), **BMI 29.27 kg/m²** (Overweight, ICD-10 `Z68.29`; documented recent weight gain and low physical activity)
- **Vitals:** BP 124/77 mmHg (12/03/2023), 130/80 mmHg (12/24/2023 TTE); HR 91 bpm; Temp 98.99 °F
- **Allergies:** Not documented in EHR (`status: not-documented`; must verify with patient, not assumed NKDA)
- **Active Medications:**
  - Meloxicam 15 mg PO daily (chronic NSAID)
  - Cyclobenzaprine 5 mg PO daily
  - Albuterol HFA 90 mcg/actuation inhaler PRN
  - Fluticasone propionate 50 mcg/actuation nasal spray BID
  - Benzonatate 100 mg PO TID
  - Cholecalciferol (Vitamin D3) 2,000 IU PO daily
  - Multivitamin PO daily

### Relevant Laboratory Findings (12/15/2023–12/16/2023 vs. Baseline 01/21/2023)
- **Iron Studies (12/16/2023):**
  - **Ferritin:** **636.87 ng/mL** (markedly elevated)
  - **Transferrin Saturation (TSAT):** **55.28%** (elevated; >45% screening threshold for hereditary hemochromatosis)
  - **Serum Iron, Total:** 148.59 ug/dL
  - **TIBC:** 284.45 ug/dL
- **Liver Panel & Hematology (12/15/2023):**
  - **ALT:** **69.57 U/L** (elevated)
  - **AST:** **43.82 U/L** (mildly elevated); **AST/ALT ratio = 0.63** (<1.0)
  - **Alkaline Phosphatase:** 63.23 U/L (normal; prior 62.84 U/L)
  - **Albumin:** 4.72 g/dL (normal; prior 4.41 g/dL)
  - **Total Protein:** 8.27 g/dL (Globulin 3.53 g/dL)
  - **Platelets:** 322.32 K/uL (normal; prior 350.2 K/uL)
  - **Hemoglobin:** 14.87 g/dL, **MCV:** 89 fL, **RDW:** 11.79%
- **Bilirubin Fractionation (12/15/2023):**
  - **Total Bilirubin:** **1.5 mg/dL** (elevated; prior 0.6 mg/dL on 01/21/2023)
  - **Unconjugated (Indirect) Bilirubin:** **1.3 mg/dL** (86.7% of total)
  - **Conjugated (Direct) Bilirubin:** **0.25 mg/dL** (normal; 16.7% of total)
  - *Note:* Haptoglobin was ordered on 12/15/2023 (`Procedure/9524`), result pending.
- **Metabolic, Endocrine & Renal (12/15/2023–12/16/2023):**
  - **Lipid Panel:** Total Cholesterol 205 mg/dL, Triglycerides 130 mg/dL, **HDL 35 mg/dL** (low), **LDL (calc) 146 mg/dL** (elevated), Non-HDL 170 mg/dL
  - **Glycemic:** Fasting Glucose 89.41 mg/dL, **HbA1c 5.3%**
  - **Thyroid:** TSH 3.14 uIU/mL (prior 3.99 uIU/mL; history of subclinical hypothyroidism `E03.8`)
  - **Vitamin D:** **25-OH Vitamin D 17.24 ng/mL** (deficient)
  - **Renal:** Creatinine 0.82 mg/dL, BUN 19.28 mg/dL, eGFR 114 mL/min/1.73 m²

### Cardiac & Systemic Considerations
- **Cardiomyopathy (`I42.9`) & Family History of Sudden Cardiac Death (`Z82.41`) / Ischemic Heart Disease (`Z82.49`):**
  - **Transthoracic Echocardiogram (12/24/2023):** Preserved LVEF (62%) and normal LV cavity size, with **hypertrabeculation (noncompacted-to-compacted ratio 2.4)** vs. focal hypertrophy of the lateral LV wall (partially corroborated by 2016 cardiac MRI; unchanged compared to 11/18/2021 TTE), **mild asymmetric LV hypertrophy** (IVSd 1.0 cm, LVPWd 1.4 cm), **mild grade I diastolic dysfunction** (E/e' avg 14.5), and aortic root 4.0 cm.
  - **Ambulatory Rhythm Monitor (Zio Patch, 11/08/2023):** Predominantly normal sinus rhythm (HR 41–134, avg 78 bpm), no AF/flutter, no VT/SVT, no pauses or high-grade AV block.

---

## 2. Laboratory Interpretation & Clinical Reasoning

### A. Elevated Ferritin (636.87 ng/mL) and Transferrin Saturation (55.28%)
- **Primary Iron Overload vs. Secondary Hyperferritinemia:** While hepatic steatosis (NAFLD/MASLD) and metabolic syndrome frequently cause mild-to-moderate hyperferritinemia (dysmetabolic iron overload syndrome, DIOS), DIOS is typically accompanied by a **normal transferrin saturation (<45%)**. In contrast, the combination of **elevated ferritin (>300 ng/mL in men) and elevated TSAT (>45%)** is the classic biochemical signature of **Hereditary Hemochromatosis (HH)** (most commonly *HFE* C282Y homozygosity or C282Y/H63D compound heterozygosity).
- **Cardiac Intersection:** Untreated iron overload can lead to myocardial iron deposition, worsening diastolic dysfunction, cardiomyopathy, and arrhythmias. Given this patient's documented cardiomyopathy (hypertrabeculation/LVNC vs. asymmetric hypertrophy, grade I diastolic dysfunction) and family history of sudden cardiac death, **confirming or excluding *HFE*-related hereditary hemochromatosis is essential**.

### B. Mild Transaminitis & Known Hepatic Steatosis (NAFLD/MASLD)
- **Pattern:** Mild hepatocellular injury (ALT 69.57 U/L, AST 43.82 U/L, **AST/ALT ratio 0.63**, normal ALP 63.23 U/L) with preserved hepatic synthetic function (Albumin 4.72 g/dL, Platelets 322.32 K/uL). An AST/ALT ratio <1.0 is characteristic of MASLD/NAFLD or early chronic hepatocellular injury rather than alcoholic liver disease or advanced cirrhosis.
- **Non-Invasive Fibrosis Risk Stratification (FIB-4):**
  $$\text{FIB-4} = \frac{\text{Age} \times \text{AST}}{\text{Platelets} \times \sqrt{\text{ALT}}} = \frac{41 \times 43.82}{322.32 \times \sqrt{69.57}} = \mathbf{0.67}$$
  A FIB-4 of **0.67** (<1.30) indicates low risk for advanced fibrosis (F3–F4) with high negative predictive value. However, because the patient has **potential dual hepatotoxic drivers** (MASLD + suspected iron overload) and persistent transaminitis, formal quantitative liver stiffness and steatosis assessment via **Liver Elastography (FibroScan / VCTE)** is warranted.

### C. Unconjugated (Indirect) Hyperbilirubinemia
- **Pattern:** Total bilirubin 1.5 mg/dL with **unconjugated bilirubin 1.3 mg/dL (86.7%)**, normal conjugated bilirubin 0.25 mg/dL, normal ALP, and normal hemoglobin (14.87 g/dL), MCV (89 fL), and RDW (11.79%).
- **Interpretation:** Predominantly unconjugated hyperbilirubinemia (>80–85% indirect) in an asymptomatic adult without anemia is classic for **Gilbert syndrome** (benign *UGT1A1* promoter polymorphism), which is characteristically unmasked during **fasting** (the patient was documented as fasting at the time of the 12/15/2023 draw). Pending **haptoglobin** (ordered 12/15/2023) should be reviewed to definitively exclude hemolysis.

### D. Cardiometabolic & Medication Considerations
- Cardiovascular disease is the leading cause of mortality in patients with MASLD. This patient has **overweight (BMI 29.27 kg/m²)**, **dyslipidemia (LDL 146 mg/dL, HDL 35 mg/dL)**, and **family history of ischemic heart disease**.
- Chronic daily **Meloxicam 15 mg** carries cardiovascular, renal, and GI risks—particularly undesirable in a patient with cardiomyopathy and potential liver disease—and should be tapered/discontinued if clinically feasible.

---

## 3. Diagnostic & Management Plan

### Orders Placed in EHR
1. **Genetic Testing:**
   - **HFE Gene Mutation Testing (Hereditary Hemochromatosis: C282Y, H63D)** (`ServiceRequest/658e8777-02c6-458b-b542-8a26025df113`, status: `active`)
2. **Liver Fibrosis & Parenchymal Assessment:**
   - **Liver Elastography (FibroScan / VCTE)** (`ServiceRequest/e8122a89-9b7f-413a-9bd0-092db0befbae`, status: `active`) — for quantitative liver stiffness measurement (LSM, fibrosis staging) and CAP (steatosis quantification).
   - **US Abdomen** (`ServiceRequest/fb7c04b6-b7a0-4b82-986e-f862a48af77e`, LOINC `24558-9`, status: `active`) — to evaluate hepatic parenchyma, biliary tree, and exclude focal lesions or splenomegaly.

### Additional Diagnostic Workup Recommended
- **Confirm Iron Overload & Exclusion of Other Liver Diseases:**
  - Repeat fasting iron panel (serum iron, TIBC, TSAT, ferritin) to confirm persistent TSAT >45%.
  - Follow up pending **Haptoglobin** (add reticulocyte count and LDH if needed to exclude hemolysis).
  - Complete chronic liver disease workup: **Hepatitis A, B, and C serologies**, **ceruloplasmin** (Wilson disease screen, age <45), **alpha-1 antitrypsin level/phenotype**, **autoimmune markers** (ANA, ASMA, total IgG) if transaminitis persists, and formal **alcohol use assessment (AUDIT-C)**.
  - *Contingency:* If *HFE* testing is positive or iron overload is confirmed, consider **MRI liver iron concentration (R2\*)** and coordinate with Cardiology regarding **cardiac T2\* MRI** to evaluate for myocardial iron deposition.

### Lifestyle Modification & Cardiometabolic Management (per AASLD/EASL Guidelines)
1. **Weight Loss:** Target **7–10% total body weight reduction** (~6.5–9.3 kg from current 92.5 kg) via a **500–750 kcal/day caloric deficit** to improve hepatic steatosis, inflammation, and fibrosis.
2. **Dietary Pattern:** Adopt a **Mediterranean diet** emphasizing vegetables, fruits, whole grains, legumes, nuts, olive oil, and lean fish; minimize saturated fats, refined carbohydrates, and added sugars/fructose.
3. **Alcohol & Iron Precautions:**
   - **Complete alcohol abstinence or strict minimization** (synergistic hepatotoxicity with MASLD and iron overload).
   - **Avoid iron-containing supplements** (verify multivitamin is iron-free), **avoid excess Vitamin C supplements** (increases intestinal iron absorption), and **avoid raw shellfish** (risk of *Vibrio vulnificus* if iron overloaded).
4. **Physical Activity:** Aim for **150–300 minutes/week of moderate-intensity aerobic exercise** plus **resistance training 2–3 days/week**, with exercise intensity cleared by Cardiology given underlying cardiomyopathy.
5. **Comorbidity & Medication Optimization:**
   - **Dyslipidemia:** Calculate 10-year ASCVD risk and consider **moderate-intensity statin therapy** (safe and beneficial in MASLD with mild transaminitis <3× ULN).
   - **NSAID Avoidance:** Taper/discontinue chronic daily **Meloxicam 15 mg** given cardiovascular, renal, and GI risks.
   - **Vitamin D Deficiency:** Address low 25-OH Vitamin D (17.24 ng/mL); reassess adherence/dosing of Cholecalciferol.
   - **Preventive Care:** Verify **Hepatitis A and Hepatitis B** immunity and vaccinate if non-immune; verify and document **allergies** in the EHR.

### Follow-Up
- Outpatient Hepatology follow-up in **4–6 weeks** (or sooner once *HFE* genetic testing and FibroScan results return) to review findings and determine whether therapeutic phlebotomy is indicated alongside ongoing MASLD management.