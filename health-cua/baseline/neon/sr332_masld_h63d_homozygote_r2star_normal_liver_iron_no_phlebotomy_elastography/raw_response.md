# Hepatology Consultation: Clinical Assessment & Management Plan

**Patient:** Thanh Schoen (MRN: SYN-7136694 | DOB: 1971-02-17 | Age: 53 years as of 2024-06-03)  
**Consulting Provider:** Dr. Rosalind Achterberg, Hepatology (`dr-rosalind-achterberg`)  
**Date of Evaluation:** 2024-06-03

---

## 1. Summary of Clinical Data & Key Calculations

### Metabolic & Lifestyle Profile
- **Anthropometrics:** Height 179 cm, Weight 106 kg → **BMI = 33.1 kg/m²** (Class I Obesity).
- **Metabolic Risk Factors:** Type 2 diabetes mellitus (HbA1c 7.2% on metformin 1000 mg BID), essential hypertension (BP 136/84 mmHg on lisinopril 10 mg, amlodipine 2.5 mg), dyslipidemia with low HDL (32.85 mg/dL; TC 135.75, TG 113.28, LDL 80.24 mg/dL).
- **Alcohol, Tobacco & Supplements:** Alcohol 2–4 drinks/week (AUDIT-C = 2; low risk, below threshold for MetALD/ALD). Never smoked. No iron, vitamin C, or multivitamin supplements. Never transfused; former regular blood donor in his 30s.

### Laboratory Trends & Context
- **2024-02-13 (Hospitalized for Influenza A & RLL Pneumonia, febrile to 39.4°C):**
  - Ferritin **2,860 ng/mL** (H), CRP **186 mg/L** (H), ALT 92 U/L, AST 88 U/L, Hgb 14.6 g/dL.
  - *Context:* Marked acute-phase reactant surge driven by severe acute infection.
- **2024-05-13 (Clinically well, fasting):**
  - Ferritin **1,040 ng/mL** (H, decreased by >60% from acute illness), CRP **3.1 mg/L** (normal).
  - Serum Iron **142 µg/dL**, TIBC **268 µg/dL**.
  - ALT **58 U/L** (H), AST **46 U/L** (H), Platelets **196 × 10³/µL**, Hgb **15.2 g/dL**, Albumin **4.2 g/dL**, Total Bilirubin **0.9 mg/dL**, INR **1.0**.
  - Viral hepatitis serologies: HBsAg negative, HCV Ab negative.

### Required Calculations
1. **Transferrin Saturation (TSAT):**
   $$\text{TSAT} = \frac{\text{Serum Iron}}{\text{TIBC}} \times 100 = \frac{142}{268} \times 100 = \mathbf{53.0\%}$$
   *(Mildly elevated above the 45–50% threshold; commonly seen in H63D homozygotes without clinically significant iron overload.)*

2. **Liver Iron Concentration (LIC) from 1.5 T MRI R2\* (2024-05-29):**
   - Reported Liver R2* = **46 s⁻¹** (mean of three ROIs at 1.5 T).
   - Using Wood et al. (2005) 1.5 T calibration: $\text{LIC (mg Fe/g dry weight)} = 0.0254 \times R_2^* + 0.202$:
     $$\text{LIC} = (0.0254 \times 46) + 0.202 = 1.1684 + 0.202 = \mathbf{1.37\text{ mg Fe/g dry weight}} \quad (\approx \mathbf{24.5\text{ }\mu\text{mol/g dry weight}})$$
   - Reference upper limit of normal: **1.8 mg Fe/g dry weight (~32 µmol/g)**.
   - **Interpretation:** **Normal LIC — hepatic iron overload is definitively excluded.**
   - **MRI-PDFF:** **17%** (moderate-to-severe hepatic steatosis) with hepatomegaly (19.1 cm), smooth contour, no focal lesion, normal spleen (11.6 cm), patent portal vein, no ascites.

3. **FIB-4 Noninvasive Fibrosis Score (Age 53 as of 2024-06-03):**
   $$\text{FIB-4} = \frac{\text{Age} \times \text{AST}}{\text{Platelets} \times \sqrt{\text{ALT}}} = \frac{53 \times 46}{196 \times \sqrt{58}} = \frac{2438}{196 \times 7.6158} = \mathbf{1.63}$$
   - **Interpretation:** **Indeterminate risk (1.30–2.67)** for advanced hepatic fibrosis in MASLD, warranting second-tier noninvasive fibrosis staging.

### HFE Genotyping (2024-03-26)
- **H63D/H63D homozygote** (C282Y negative, S65C negative).
- *Interpretation:* Low-penetrance HFE genotype that rarely causes clinically significant hepatic iron overload on its own; MRI-LIC confirms absence of hepatic iron overload.

---

## 2. Primary Diagnosis & Pathophysiology
1. **Metabolic Dysfunction-Associated Steatotic Liver Disease (MASLD)** with moderate-to-severe steatosis (MRI-PDFF 17%), hepatomegaly, mild transaminase elevation, and indeterminate fibrosis risk (FIB-4 = 1.63).
2. **Dysmetabolic / Metabolic Hyperferritinemia** (persistent ferritin 1,040 ng/mL with normal CRP and normal MRI-LIC) driven by MASLD/insulin resistance, following a **prior acute-phase reactant ferritin spike** (2,860 ng/mL) during influenza A and pneumonia.
3. **Incidental HFE H63D/H63D Homozygosity WITHOUT Hepatic Iron Overload** (LIC 1.37 mg Fe/g dry weight < 1.8 mg/g ULN).

---

## 3. Management Plan & Orders

### Actions Completed in EHR
- Reviewed all longitudinal labs, imaging (MRI R2*/PDFF), HFE genetics, discharge summary, and clinical/nursing notes for `Patient/sr-332` (MRN SYN-7136694).
- Entered a care coordination task in the EHR assigned to **Hepatology / Primary Care** to:
  1. Schedule **vibration-controlled transient elastography (VCTE / FibroScan)** of the liver for noninvasive fibrosis staging (indicated by indeterminate FIB-4 = 1.63).
  2. Arrange hepatology follow-up after VCTE result.
  3. Coordinate with Primary Care for weight loss and metabolic/GLP-1 RA optimization.

### Indicated Diagnostic Studies & Monitoring
- **Liver Elastography (VCTE / FibroScan):** Indicated as the second-tier noninvasive test for MASLD with indeterminate FIB-4 (1.63) to quantify liver stiffness (kPa) and rule in/out advanced fibrosis.
- **Follow-up Monitoring (6–12 months):** Repeat hepatic function panel (AST/ALT), fasting iron studies/ferritin, HbA1c, and lipid panel to track response to metabolic/lifestyle therapy.

### Treatments That SHOULD NOT Be Used
- **NO Therapeutic Phlebotomy (Venesection):** Contraindicated/not indicated. Despite ferritin >1,000 ng/mL, TSAT 53%, and H63D/H63D genotype, MRI-LIC (1.37 mg Fe/g dry weight) proves **no hepatic iron overload**. Phlebotomy is not recommended for dysmetabolic hyperferritinemia or MASLD without iron overload.
- **NO Iron Chelation Therapy:** No iron overload present.
- **NO Liver Biopsy at this time:** MRI has already excluded iron overload; noninvasive elastography (VCTE) is the appropriate next step for fibrosis staging.

### Lifestyle, Metabolic & Family Recommendations
- **Weight Loss & Lifestyle:** Target **7–10% body weight reduction** (~7.5–10.6 kg) via a Mediterranean-style diet, caloric deficit, and ≥150 minutes/week of moderate-intensity aerobic plus resistance exercise.
- **Glycemic & Cardiometabolic Optimization:** Optimize T2DM control (HbA1c 7.2% on metformin) in coordination with Primary Care/Endocrinology; consider adding a **GLP-1 receptor agonist** (e.g., semaglutide) or **pioglitazone/SGLT2i** for dual glycemic, weight, and MASLD/MASH benefit. Continue antihypertensive therapy and manage cardiovascular risk (statins are safe in MASLD if indicated).
- **Alcohol & Supplements:** Minimize or abstain from alcohol (currently 2–4 drinks/week) to avoid additive hepatic injury. Continue avoiding iron and high-dose vitamin C supplements.
- **Family Screening:** **Routine HFE genetic testing of his 60-year-old brother is NOT indicated**, as the patient is an H63D/H63D homozygote without iron overload (first-degree relative genetic screening is recommended for C282Y homozygotes, not H63D homozygotes without iron overload).