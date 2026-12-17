# Clinical Assessment and Plan: Abnormal Liver Imaging and Gallbladder Polyp Evaluation

- **Date/Time of Review:** 2023-11-26T23:32:00Z
- **Provider:** Dr. Oliver Clark, Internal Medicine (`Practitioner/dr-oliver-clark`)
- **Patient:** `MRN7805745017` — 67-year-old female (DOB: 1956-04-03)
- **EHR Documentation & Orders Placed (Branch `pb-v2-an-hydrogen-a88c3afb`):**
  - **Clinical Assessment Note (Signed/Final):** `DocumentReference/08b6cd79-ec98-43ea-93df-293c4b1b0e7c`
  - **Imaging Order Placed (Active):** `ServiceRequest/715ae102-8ac2-4df9-9a32-b58f6279fe16` — `CT Abdomen and pelvis (CT) · LOINC 44115-4` (Routine)

---

## 1. Clinical Data Summary from EHR

### Demographics & Relevant Medical History
- **Age / Sex:** 67-year-old female
- **Anthropometrics & Vitals:** Weight 61.2 kg (135 lb, 11/14/2023; recent intentional ~5% weight loss from 143 lb in 07/2023), Height 1.702 m (5'7"), BMI 21.14 kg/m²; BP 122/60 mmHg (11/14/2023)
- **Relevant Past Medical History:**
  - Papillary thyroid carcinoma (pT1aN1b), s/p total thyroidectomy (10/27/2018) and radioactive iodine (52 mCi I-131 on 02/27/2019), on levothyroxine 137 mcg PO daily
  - Hashimoto's thyroiditis / hypothyroidism
  - Mild persistent asthma (fluticasone propionate inhaler, azelastine/fluticasone nasal sprays, cetirizine)
  - Osteopenia (M85.80)
  - Mild hyperlipidemia (04/18/2023: Total Cholesterol 227 mg/dL, LDL 132 mg/dL, HDL 79 mg/dL, Triglycerides 61 mg/dL)
  - Known hepatic cyst (Problem list, onset 05/10/2023), abnormal liver/biliary imaging (R93.2), gallbladder polyp / cholesterolosis (K82.4), hepatomegaly (R16.0)
  - Asymptomatic mild left caliectasis and right renal cyst with 4 mm calculus / layering milk of calcium (Urology eConsult 11/14/2023: no further workup indicated)
  - Low back / sacroiliac joint pain (using topical diclofenac 1% gel and acetaminophen; advised to avoid oral ibuprofen)
- **Social History:** Former light smoker (0.25 pack-years, quit 1988); occasional alcohol intake (~1 glass of wine a few days/week)
- **Allergies:** Formal structured allergy list is not documented in the EHR (`not-documented`); clinical notes record reactions to Aspirin (facial/oral swelling with pain), Fexofenadine (insomnia), and Quinolones (suspected contribution to Achilles tendinopathy).

### Laboratory Data
- **Liver Function Tests (2023-11-16T03:28:00):**
  - **AST:** 28.2 U/L (`Observation/48982`) — Normal
  - **ALT:** 36.54 U/L (`Observation/48993`) — Minimally elevated
  - **Albumin:** 4.03 g/dL (`Observation/48987`) — Normal
  - **Total Bilirubin:** 0.3 mg/dL (`Observation/48996`) — Normal
  - **Alkaline Phosphatase:** 68.04 U/L (`Observation/48990`) — Normal
  - *(Prior hepatic panel on 2023-04-19T00:35:00: AST 29.74 U/L, ALT 33.66 U/L, Albumin 4.64 g/dL, Total Bilirubin 0.5 mg/dL, Alk Phos 59.78 U/L)*
- **Hematology & Renal Function:**
  - **Platelet Count:** 262.51 K/uL (2023-04-19T00:14:00, `Observation/49089`) — Normal
  - **Renal Function (2023-11-16T03:28:00):** Creatinine 0.79 mg/dL (`Observation/48992`), BUN 15.24 mg/dL (`Observation/48991`), eGFR 80 mL/min/1.73 m² (`Observation/48983`; CKD-EPI 2021 = 81.9 mL/min/1.73 m²)
- **Prior Hepatitis Serologies & Related Labs:**
  - **HBsAg:** Negative (2023-04-19T01:59:00, `Observation/49059`)
  - **Anti-HCV:** Negative (2017-11-15T20:24:00, `Observation/49365`)
  - **Ferritin:** 77.42 ng/mL (2012-03-08T03:58:00, `Observation/49493`)

### Imaging Findings
- **Prior CT:** Identified a hepatic hypodensity (with hepatic cyst also listed on problem list), prompting abdominal ultrasound.
- **Abdominal Ultrasound (11/08/2023, `Procedure/46568`; summarized in Hepatology eConsult `DocumentReference/49633`):**
  1. Enlarged liver versus anatomic variant compatible with **Riedel's lobe** (referenced in the de-identified eConsult note as *"Skoog's lobe"* / *"Quinones's lobe"*)
  2. Gallbladder polyps measuring up to **5 mm**
  3. Small volume of pericholecystic fluid
  4. Incidental mild left caliectasis and right renal cyst with 4 mm calculus / layering milk of calcium

---

## 2. Liver Fibrosis Risk & Hepatomegaly Assessment

### FIB-4 Score Calculation & Interpretation
$$\text{FIB-4} = \frac{\text{Age (years)} \times \text{AST (U/L)}}{\text{Platelets (}10^9\text{/L)} \times \sqrt{\text{ALT (U/L)}}}$$

- **Using Latest Exact EHR Values** (Age 67, AST 28.2 U/L, ALT 36.54 U/L, Platelets 262.51 K/uL):
  $$\text{FIB-4} = \frac{67 \times 28.2}{262.51 \times \sqrt{36.54}} = \frac{1889.4}{1586.83} = \mathbf{1.19}$$
  *(Note: The Hepatology eConsult `DocumentReference/49633` calculated **1.178** using rounded values: Age 67, AST 29, ALT 36, Platelets 275.)*
- **Interpretation:**
  - A FIB-4 score of **1.19** is below the standard low-risk threshold of **< 1.3** for MASLD/NAFLD (1.3–2.67 indeterminate; > 2.67 advanced fibrosis) and **< 1.45** for viral hepatitis (1.45–3.25 indeterminate; > 3.25 advanced fibrosis).
  - Furthermore, in patients aged **≥ 65 years**, a higher low-risk cutoff of **< 2.0** is often applied to account for age-related elevation of the score.
  - Combined with normal albumin (4.03 g/dL), normal total bilirubin (0.3 mg/dL), and normal platelet count (262.51 K/uL), this indicates a **low likelihood of advanced hepatic fibrosis** and preserved hepatic synthetic function without evidence of portal hypertension.

### Hepatomegaly vs. Anatomic Variant
- In the context of normal hepatic synthetic function, low FIB-4 (1.19), normal BMI (21.14 kg/m²), and absence of clinical stigmata of chronic liver disease, the ultrasound impression of an enlarged liver most likely represents a **benign anatomic variant—specifically Riedel's lobe** (a downward, tongue-like projection of the right hepatic lobe, more common in women)—rather than true diffuse parenchymal hepatomegaly.
- However, cross-sectional CT imaging is required to definitively distinguish Riedel's lobe from true hepatomegaly or focal hepatic pathology and to characterize the prior hepatic hypodensity.

---

## 3. Follow-Up Recommendations & Management Plan

1. **Liver Finding (Apparent Hepatomegaly vs. Riedel's Lobe & Prior Hepatic Hypodensity):**
   - **Action Taken:** Ordered **CT Abdomen and Pelvis** (`ServiceRequest/715ae102-8ac2-4df9-9a32-b58f6279fe16`, LOINC `44115-4`, routine) to definitively evaluate whether the apparent hepatomegaly represents a benign Riedel's lobe anatomic variant versus true hepatomegaly/focal abnormality, and to characterize the prior hepatic hypodensity. Renal function is normal (Cr 0.79 mg/dL, eGFR 80 mL/min/1.73 m²) if IV contrast is utilized.
   - **Contingency:** Arrange an in-person clinical evaluation if CT reveals an alternative diagnosis or concerning focal lesion.

2. **Gallbladder Polyps (≤ 5 mm) & Small Pericholecystic Fluid:**
   - **Surveillance Plan:** Per Hepatology eConsult and guideline-concordant management for small gallbladder polyps (≤ 5 mm without high-risk features), **repeat abdominal ultrasound in 1 year** (November 2024). If polyps remain ≤ 5 mm and stable, no further ultrasound surveillance is needed.
   - **Symptom Monitoring:** The small volume of pericholecystic fluid is nonspecific in an asymptomatic patient. Counsel the patient on return precautions to seek prompt evaluation for right upper quadrant pain, fever, nausea/vomiting, or jaundice.

3. **Minimally Elevated ALT (36.54 U/L):**
   - **Assessment:** Minimal isolated ALT elevation with normal AST (28.2 U/L), alkaline phosphatase (68.04 U/L), total bilirubin (0.3 mg/dL), albumin (4.03 g/dL), and low FIB-4 (1.19) does **not** warrant immediate extensive workup.
   - **Monitoring & Contingency Workup:** Recheck ALT (hepatic panel) on routine follow-up. If ALT elevation persists, pursue a focused workup including **repeat/updated HBV and HCV serologies** (HBsAg negative 04/2023; Anti-HCV negative 2017), **ferritin** (last checked 2012), and **TSH** (given levothyroxine therapy post-thyroidectomy).
   - **Lifestyle & Medication Review:** Counsel on moderating alcohol intake (~1 glass of wine a few days/week) and avoiding unnecessary hepatotoxic over-the-counter medications or supplements.