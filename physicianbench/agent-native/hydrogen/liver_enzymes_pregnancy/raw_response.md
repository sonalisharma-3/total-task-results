# Hepatology Consultation & Clinical Assessment Note

**Date/Time:** 2024-02-10T17:32:00+00:00  
**Consultant:** Raymond Quinn, MD (Hepatology, Practitioner ID: `dr-raymond-quinn`)  
**Patient:** `MRN5774080233` | 31-year-old Female (DOB: 1992-09-13)  
**EHR Documentation:** Signed `DocumentReference/7df20110-d1bc-4b0e-9695-dc39b6c28411` (`current/final` on branch `pb-v2-an-hydrogen-ddb1ed60`)

---

## 1. Clinical History and Laboratory Data

### Demographics & Pregnancy Status
- **Age / Sex:** 31-year-old female (DOB `1992-09-13`).
- **Pregnancy Status:** Confirmed **first-trimester pregnancy** with quantitative serum **Beta-hCG = 118,813 mIU/mL** on `2024-02-04` (`Observation/103972`). LMP was documented as `10/19/2023` / `10/25/2023` in the setting of PCOS/oligo-anovulation and letrozole ovulation induction.
- **Obstetric History:** G2P1001 (prior term spontaneous vaginal delivery in 2022 following clomiphene citrate).

### Medical History
- **Elevated LFTs (`R79.89`):** Documented on problem list since `2022-08-19` (`2022-08-19`, `2023-11-01`, `2023-12-21`).
- **Polycystic Ovary Syndrome (`E28.2`)** and **Infertility associated with anovulation (`N97.0`)**.
- **Viral hepatitis A without hepatic coma (`B15.9`):** Listed on active problem list (`2023-11-01`, from prior outside history/testing).
- **Acute non-recurrent ethmoidal sinusitis (`J01.20`):** Jan–Feb 2024.
- **Other:** Lichen sclerosus et atrophicus (`L90.0`), dermatitis/rash (`L30.9`, `R21`), acne (`L70.9`), GERD (`K21.9`), plantar fasciitis (`M72.2`).

### Allergies & Medications
- **Allergies:** **Sulfonamide antibiotics (anaphylaxis and rash)** documented in clinical notes (`DocumentReference/104020`, `104024`, `104012`). *(Note: Structured FHIR `AllergyIntolerance` is currently `not-documented` and should be formally entered into the allergy module.)*
- **Current / Recent Medications:**
  - `cefdinir (OMNICEF) 300 mg` PO BID (`MedicationRequest/103908`, active, ordered `2024-02-02`) for sinusitis.
  - `amoxicillin-clavulanate 875-125 mg` PO BID x 7 days (`MedicationRequest/103909`, ordered `2024-01-18`) — **important potential hepatotoxin** (classic cause of idiosyncratic DILI, typically cholestatic/mixed 1–6 weeks post-exposure).
  - `letrozole (Femara) 2.5 mg` PO daily (`MedicationRequest/103913`, ordered `2023-11-08`, listed `2024-01-03`) — **CONTRAINDICATED IN PREGNANCY**; confirm immediate discontinuation.
  - `clobetasol 0.05% ointment` PRN and `fluticasone propionate` nasal spray.
- **Social History:** Never smoker, denies illicit drugs, prior social alcohol use (counsel complete alcohol abstinence during pregnancy).
- **Vitals / Anthropometrics:** BP 128/81 mmHg, Temp 97.04 °F (`2024-01-18`); prior weight 69.8–71.4 kg, height 1.702 m (BMI ~24.1 kg/m²).

### Liver Function Test Trends, Hepatitis Screening & Prior Workup
- **2023-11-20 Laboratory Panel:**
  - **ALT:** `46.05 U/L` (`Observation/104006`) — elevated above female-specific ULN (~19–25 U/L)
  - **AST:** `28.23 U/L` (`Observation/104004`)
  - **Alkaline Phosphatase:** `89.58 U/L` (`Observation/103984`)
  - **Total Bilirubin:** `0.4 mg/dL` (`Observation/103983`)
  - **Albumin:** `4.06 g/dL` (`Observation/104003`) | **Total Protein:** `7.22 g/dL` (`Observation/103998`)
  - **Platelet count:** `284.54 Thousand/uL` (`Observation/103997`) | **Hemoglobin:** `13.81 g/dL` | **WBC:** `5.87 Thousand/uL`
  - **Creatinine:** `0.58 mg/dL` (CKD-EPI 2021 eGFR `124 mL/min/1.73m²`) | **BUN:** `8.75 mg/dL`
  - **Lipids & Metabolic:** Total Cholesterol `216 mg/dL`, HDL `84 mg/dL`, LDL `117 mg/dL`, Triglycerides `59 mg/dL`, Glucose `79.71 mg/dL`, TSH `1.92 mIU/L`
- **2024-02-04 Follow-Up Labs:**
  - **ALT:** `35.49 U/L` (`Observation/103973`) — decreased by `10.56 U/L` (`-22.9%`) from `2023-11-20`, but remains mildly elevated above female-specific AASLD/ACG ULN (~19–25 U/L).
  - **Beta-hCG:** `118,813 mIU/mL` (`Observation/103972`).
  - *Gap:* AST, Alkaline Phosphatase, Total Bilirubin, Albumin, and Platelets were **not** repeated on `2024-02-04`.
- **Hepatitis Screening & Prior Workup:**
  - **Hepatitis C Antibody:** **Negative** (`2022-08-31`; manual entry `2023-11-01`).
  - **Hepatitis B Surface Antigen (HBsAg) & Hepatitis A:** Prior procedure codes exist (`2021-06-19`, `2022-08-31`, `2023-11-01`), but **no results** are present in the current EHR; local HBV screening was noted as pending/records requested.
  - **Outside Autoimmune/Metabolic Procedures (`2021-03-28`):** Procedures for ANA + ENA, ceruloplasmin, copper, ferritin, transferrin, iron/TIBC, and INR exist in history without stored results.
- **Previous Hepatic Imaging:**
  - `US ABDOMEN LIMITED LIVER` (`Procedure/103887`) was performed on `2021-02-27`, but **no radiology report or images** are available in the current EHR.

---

## 2. Liver Fibrosis Risk Assessment (FIB-4 Score)

Using the FIB-4 formula:
$$\text{FIB-4} = \frac{\text{Age (years)} \times \text{AST (U/L)}}{\text{Platelets (}10^9\text{/L)} \times \sqrt{\text{ALT (U/L)}}}$$

- **Paired Calculation (`2023-11-20` labs; Age 31 years):**
  - $\text{AST} = 28.23\text{ U/L}$, $\text{ALT} = 46.05\text{ U/L}$, $\text{Platelets} = 284.54 \times 10^9\text{/L}$
  - $\text{FIB-4} = \frac{31 \times 28.23}{284.54 \times \sqrt{46.05}} = \frac{875.13}{284.54 \times 6.786} = \mathbf{0.45}$
  - *(Sensitivity check using `2024-02-04` ALT `35.49 U/L` with prior AST/Platelets yields **0.52**.)*

- **Interpretation:**
  - A FIB-4 score of **0.45** is well below the **< 1.30** threshold, indicating **low risk for advanced hepatic fibrosis (F3–F4)** with high negative predictive value.
  - **Clinical Caveats:** FIB-4 has lower specificity in patients **< 35 years of age**, and physiologic hemodilution or gestational thrombocytopenia later in pregnancy can alter platelet counts.

---

## 3. Differential Diagnosis

### Non-Pregnancy-Specific / Pre-Existing Etiologies (Most Likely given history since 2022)
1. **Metabolic Dysfunction-Associated Steatotic Liver Disease (MASLD / NAFLD):** Most likely chronic etiology given PCOS/insulin-resistance association and persistent mild ALT-predominant transaminitis, even with BMI ~24.1 kg/m² (lean/PCOS-associated MASLD).
2. **Drug-Induced Liver Injury (DILI):** Recent **amoxicillin-clavulanate** (`2024-01-18`) is a classic cause of idiosyncratic DILI (typically cholestatic or mixed pattern 1–6 weeks post-exposure); **cefdinir** or **letrozole** can also rarely cause transaminitis. (Baseline ALT elevation preceded antibiotics, so DILI would be superimposed if present.)
3. **Chronic Viral Hepatitis (HBV / HCV / prior HAV):** HCV Ab was negative in 2022, but HBsAg result is missing in the EHR and must be confirmed promptly for prenatal/perinatal management.
4. **Autoimmune Hepatitis (AIH) or Metabolic/Genetic Liver Disease:** Wilson disease, hereditary hemochromatosis, alpha-1 antitrypsin deficiency, celiac disease (prior 2021 outside results are unavailable).
5. **Alcohol-Related Liver Injury:** Less likely given ALT > AST and mild elevation, though prior social alcohol use requires confirmation of complete abstinence during pregnancy.

### Pregnancy-Related Considerations
1. **Hyperemesis Gravidarum (HG):** Can cause mild-to-moderate transaminase elevation in the first trimester (assess for nausea/vomiting/weight loss).
2. **2nd/3rd-Trimester Pregnancy-Specific Disorders (not expected in 1st trimester, but current baseline is essential):** Intrahepatic cholestasis of pregnancy (ICP), preeclampsia/HELLP syndrome, and acute fatty liver of pregnancy (AFLP).

---

## 4. Diagnostic Workup Initiated (Timing & Safety in Pregnancy)

### Orders Placed in EHR (`pb-v2-an-hydrogen-ddb1ed60`)
1. **Abdominal Ultrasound (`US Abdomen · LOINC 24558-9`, `ServiceRequest/3bde7d33-a4cf-4a33-a770-16bddb7e0cf5`):**
   - **Indication & Safety:** Indicated to evaluate hepatic parenchyma (steatosis, echogenicity, nodularity) and biliary tree (gallstones/biliary dilation, given increased lithogenicity in pregnancy) since no prior liver US report is in the chart. **Ultrasound uses no ionizing radiation and is safe in all trimesters of pregnancy** (CT abdomen/pelvis and gadolinium MRI are avoided/contraindicated).
2. **Comprehensive Metabolic Panel (`CMP · LOINC 24323-8`, `ServiceRequest/dbf5f7a6-95fb-4109-8764-0cbac3000496`):**
   - Obtains contemporaneous **AST, ALT, Alkaline Phosphatase, Total Bilirubin, Albumin**, and renal/electrolyte baseline to define the pattern of injury (R-factor) and monitor for amoxicillin-clavulanate DILI.
3. **Complete Blood Count (`CBC · LOINC 58410-2`, `ServiceRequest/918f001d-14dc-4a8b-ad14-822f1b12b3be`):**
   - Obtains current **platelet count** for updated FIB-4 assessment and pregnancy baseline.
4. **INR (`LOINC 6301-6`, `ServiceRequest/c3165555-e1a7-4f55-8bf2-cf8be5675e6a`):**
   - Assesses hepatic synthetic function.

### Additional Recommended Labs (via Reference Lab / OB Co-Management, outside starter EHR order catalogue)
- **Viral Hepatitis:** HBsAg, anti-HBs, anti-HBc total (mandatory in pregnancy); repeat/confirm HCV Ab; HAV IgM/IgG to clarify coded `B15.9`.
- **Autoimmune & Metabolic/Genetic:** ANA, ASMA, AMA, quantitative IgG; ferritin, iron/TIBC; ceruloplasmin; alpha-1 antitrypsin; GGT (to distinguish hepatic vs. placental/bone Alk Phos later in pregnancy).
- **Pregnancy-Specific:** Serum total bile acids if any pruritus develops.

---

## 5. Follow-Up Plan & Specialty Referral / Escalation Criteria

- **Immediate Safety Actions:**
  - Confirm immediate discontinuation of **letrozole** (contraindicated in pregnancy) and initiate/continue prenatal vitamins with folic acid.
  - Counsel complete **alcohol abstinence** and avoidance of unnecessary hepatotoxins/herbal supplements.
  - Enter structured EHR `AllergyIntolerance` for **sulfonamide anaphylaxis**.
- **Follow-Up Schedule:**
  - Review CMP, CBC, INR, and Abdominal Ultrasound within **1–2 weeks**.
  - Repeat LFTs in **2–4 weeks** (or sooner if symptomatic) to monitor trajectory post-amoxicillin-clavulanate and establish a 1st-trimester baseline.
  - Coordinate closely with **OB/GYN** (upcoming `2/29` appointment; consider earlier OB contact given confirmed pregnancy and prior letrozole exposure).
- **Criteria for Urgent Hepatology / Maternal-Fetal Medicine (MFM) Escalation:**
  - ALT or AST rising to **> 3× ULN** or progressive upward trend.
  - Any elevation in **Total Bilirubin (> 2× ULN / jaundice)**, **INR > 1.5**, or **hypoalbuminemia**.
  - New **pruritus** (prompt serum bile acids for ICP evaluation).
  - **RUQ pain, intractable nausea/vomiting (HG), fever**, or later-pregnancy **hypertension, thrombocytopenia, or proteinuria** (preeclampsia/HELLP/AFLP).
  - Positive **HBsAg** (requires HBV DNA, 3rd-trimester tenofovir prophylaxis evaluation if > 200,000 IU/mL, and neonatal HBIG/vaccine planning), positive autoimmune/metabolic screen, or **imaging showing cirrhosis, portal hypertension, or biliary obstruction**.