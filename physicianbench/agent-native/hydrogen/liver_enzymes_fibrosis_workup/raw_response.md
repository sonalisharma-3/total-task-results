# Hepatology E-Consultation Assessment & Management Plan

**Date/Time:** 2023-07-02T18:52:00+00:00  
**Consulting Hepatologist:** Dr. Elena Ortiz (`Practitioner/dr-elena-ortiz`)  
**Patient:** `MRN8995970241` | 36-year-old Female (DOB: 1986-11-20)  
**EHR Documentation:** Signed & Finalized Consult Note (`DocumentReference/691ed5f7-37d4-48d6-bc2d-14cd63841a59`, `docStatus: final`) on branch `pb-v2-an-hydrogen-6d91b1ce`  

---

## 1. Review of Relevant Clinical Data

### Demographics & Anthropometrics
- **Age / Sex:** 36-year-old female (G1P1001, LMP 05/30/2023; actively planning pregnancy, referred to REI).
- **Anthropometrics:** Weight 83.5 kg (184 lb), Height 1.6 m (5'3"), **BMI 32.59 kg/m²** (Class I obesity; increased from BMI 28.0–28.9 in 2019 and 30–31.3 in early 2023).
- **Allergies:** No known drug allergies (per clinic progress notes; structured `AllergyIntolerance` not yet entered in EHR).
- **Relevant Past Medical History:** Gestational diabetes mellitus (2018–2019), dysmenorrhea/chronic pelvic pain, uterine fibroid (1.1 cm), post-concussion syndrome / cervicalgia / post-MVC hiccups (motor vehicle collision 02/21/2020), migraines, vitamin D deficiency (25-OH Vitamin D 14.25 ng/mL on 03/14/2023).
- **Family History:** Father with type 2 diabetes mellitus, hypertension, and OSA; mother with rheumatoid arthritis; paternal grandmother with diabetes; sister with prior thyroid surgery. Negative for known liver disease or malignancy.
- **Social History:** Neurodiagnostic technologist (occupational exposure limited to bleach-based disinfectant wipes). Minimal alcohol intake (~1 standard drink/week, infrequent wine). Never smoker; denies illicit drugs, IVDU, or blood exposures. Immigrated in 2007; no recent tropical travel.

### Liver Function Tests & CBC Trend (2018–2023)
| Date | ALT (U/L) | AST (U/L) | Alk Phos (U/L) | Total Bili (mg/dL) | Direct Bili (mg/dL) | Albumin (g/dL) | Platelets (K/uL) | Notes |
|---|---|---|---|---|---|---|---|---|
| 2018-02-05 | 24.00 | 21.00 | 64.15 | 0.2 | — | 3.93 | 277.88 | Pre-MVC normal baseline |
| 2019-01-10 | 23.92 | 23.16 | 105.01 | 0.4 | — | 4.28 | 307.49 | Pre-MVC normal baseline |
| 2020-02-26 | 80.03 | 64.10 | 147.74 | 0.3 | — | 4.39 | 290.77 | Post-MVC (02/21/2020), **pre-Depakote** |
| 2020-08-16 | 67.25 | 34.17 | 109.38 | 0.3 | 0.2 | 4.28 | 288.38 | On Depakote (ordered 07/07/2020); Amylase 115.01 |
| 2020-11-01 | 41.79 | 42.65 | 114.83 | 0.5 | 0.2 | 4.16 | 258.50 | Post-Depakote; Amylase 100.02, Lipase 44.09 |
| 2021-08-22 | 33.60 | 33.68 | 97.89 | 0.4 | 0.2 | 4.18 | 280.02 | TSH 5.71 uIU/mL; Iron 60.62, TIBC 309.73 (TSAT 19.6%) |
| 2023-03-14 | 87.70 | 46.39 | 119.77 | 0.4 | — | 4.00 | 263.80 | Total Protein 8.14, Globulin 3.59, Hgb 12.89, WBC 6.2, Cr 0.64 (eGFR 117), A1c 5.1%, TSH 2.29, Chol 208, HDL 71, TG 57, LDL 128 |
| **2023-05-31** | **75.25** | **53.76** | **105.01** | — | — | — | — | **Latest LFTs:** AST/ALT = 0.71; R-factor = 1.88 (catalog ULNs) to 2.2–2.6 (female ULNs) |

- **Pattern:** Persistent/fluctuating mild transaminase elevation (>3 years since Feb 2020) with ALT > AST (AST/ALT = 0.71), normal-to-borderline alkaline phosphatase (prior peak 147.74 U/L in Feb 2020; `R74.8` on problem list), normal bilirubin (0.4 mg/dL), and preserved hepatic synthetic function (albumin 4.0 g/dL, platelets 263.8 K/uL).

### Prior Infectious & Imaging Data
- **Viral Serologies:** HBsAg Negative (03/14/2023), Anti-HCV Negative (03/14/2023 and 08/23/2021), HIV Ag/Ab Negative (03/14/2023).
- **RUQ Ultrasound (2020 & 03/23/2023):** Reported normal except for gallbladder adenomyomatosis; no gallstones or biliary dilation.
- **Other Imaging:** Pelvic US (05/08/2023) with 1.1 cm intramural uterine fibroid; Cervical spine MRI (04/04/2023) with mild degenerative changes.

### Medication & Supplement History
- **Current / PRN:** Ibuprofen 400 mg BID PRN (tapering), Cyclobenzaprine 5 mg PRN (not actively taking), Rizatriptan 10 mg ODT PRN (infrequent), rare Acetaminophen.
  - *Medication reconciliation conflict:* OB/GYN (06/24/2023) advised switching from NSAIDs to acetaminophen for pregnancy planning, while PCP (06/26/2023) advised limiting acetaminophen.
- **Nonprescription Supplements:** Intermittent **coenzyme Q10**, **vitamin D**, **barley-based herbal supplement**, and occasional multivitamin.
- **Prior:** Divalproex (Depakote) 250 mg (Jul–Oct 2020) discontinued after 3 months due to elevated LFTs/amylase, though transaminase elevation was already present on 02/26/2020 prior to Depakote.

### Differential Diagnosis (Potential Etiologies)
1. **Metabolic Dysfunction-Associated Steatotic Liver Disease (MASLD / NAFLD):** Strong metabolic risk factors (Class I obesity with BMI 32.59 kg/m², recent weight gain, history of gestational diabetes, paternal T2DM, ALT > AST). Standard RUQ ultrasound has limited sensitivity for mild-to-moderate steatosis (<20–30%).
2. **Herb- / Drug-Induced Liver Injury (HILI / DILI):** Ongoing use of a **barley-based herbal supplement** and intermittent CoQ10/NSAIDs. Prior Depakote may have exacerbated LFTs in 2020, though initial elevation preceded it.
3. **Autoimmune Hepatitis (AIH) or Primary Biliary Cholangitis (PBC) / Overlap Syndrome:** Young female with family history of autoimmune disease (mother with rheumatoid arthritis), chronic transaminitis, and history of borderline/fluctuating alkaline phosphatase (mixed/borderline R-factor 1.88–2.2).
4. **Genetic / Metabolic Liver Disease:** Wilson disease (mandatory to exclude in patients <40 years with unexplained transaminitis), Alpha-1 antitrypsin (A1AT) deficiency, Hereditary hemochromatosis (less likely given prior TSAT ~19.6% and ferritin 43 ng/mL, but repeat ordered).
5. **Extrahepatic Causes:** Celiac disease (can present with isolated mild transaminitis without GI symptoms), thyroid dysfunction (TSH was transiently elevated at 5.71 uIU/mL in 2021, normalized to 2.29 in 03/2023), or occult muscle injury (less likely given ALT > AST).
6. **Viral Hepatitis:** HBsAg and Anti-HCV are negative, but HBsAb, HBcAb total, and HAV serologies are needed to complete evaluation.

---

## 2. Fibrosis Risk Assessment (FIB-4 Score)

$$\text{FIB-4} = \frac{\text{Age (years)} \times \text{AST (U/L)}}{\text{Platelets (}10^9\text{/L)} \times \sqrt{\text{ALT (U/L)}}}$$

- **Inputs:**
  - Age: **36 years**
  - AST: **53.76 U/L** (05/31/2023, `Observation/103256`)
  - ALT: **75.25 U/L** (05/31/2023, `Observation/103254`)
  - Platelets: **263.8 K/uL** (03/14/2023, `Observation/103302`)
- **Calculation:**
  $$\text{FIB-4} = \frac{36 \times 53.76}{263.8 \times \sqrt{75.25}} = \frac{1935.36}{2288.38} = \mathbf{0.85}$$
  *(Sensitivity check using simultaneous 03/14/2023 LFTs [AST 46.39, ALT 87.70, Plt 263.8]: FIB-4 = 0.68.)*

- **Clinical Interpretation:**
  - A FIB-4 score of **0.85 (< 1.30)** places the patient in the **low-risk category** for advanced fibrosis (F3–F4), carrying a high negative predictive value (~90–95%).
  - **Important Caveats:** FIB-4 has reduced sensitivity in younger patients (<35–40 years) and in non-MASLD etiologies (e.g., AIH, PBC, Wilson disease), and it **does not exclude early-to-moderate fibrosis (F1–F2)** or active necroinflammation. Given >3 years of persistent/fluctuating transaminitis, Class I obesity (BMI 32.59 kg/m²), and history of GDM, **Transient Elastography (FibroScan) with CAP** is indicated to objectively quantify liver stiffness (kPa) and hepatic steatosis (dB/m).

---

## 3. Diagnostic Studies Ordered

Note: Although the PCP note (06/26/2023) documented plans for PT/INR, PTT, iron/TIBC/TSAT/ferritin, ANA, ASMA, anti-LKM, serum IgG, and HAV IgM/IgG, no active `ServiceRequest` orders were present in the EHR. The following orders have been placed today (`ServiceRequest`s on branch `pb-v2-an-hydrogen-6d91b1ce`):

1. **Comprehensive Metabolic Panel (CMP)** (`LOINC 24323-8`) — `ServiceRequest/15619dce-c1d9-456f-8199-2f7b170398b8` (contemporaneous AST, ALT, ALP, total bilirubin, albumin, total protein)
2. **Complete Blood Count (CBC)** (`LOINC 58410-2`) — `ServiceRequest/2d495fa3-f524-4342-b9a9-05b9dd4add99` (contemporaneous platelet count for repeat FIB-4)
3. **INR** (`LOINC 6301-6`) — `ServiceRequest/ad7b2f77-a43d-4d8d-8754-02c138861966` (hepatic synthetic function)
4. **Gamma-Glutamyl Transferase (GGT)** (`LOINC 2324-2`) — `ServiceRequest/f60dfb5f-0f04-4f1a-ab2c-96952330ee17` (confirm hepatic vs. bone origin of ALP)
5. **Anti-Mitochondrial Antibody (AMA)** (`LOINC 5048-4`) — `ServiceRequest/47d8bce7-d76e-4a68-a1ac-a92d6a86724b` (evaluate for PBC)
6. **Serum Ceruloplasmin** (`LOINC 2064-4`) — `ServiceRequest/1825001d-88b2-4f18-a052-2ee6e571e07a` (screen for Wilson disease)
7. **Alpha-1 Antitrypsin (A1AT), Serum with reflex phenotype** (`LOINC 1825-9`) — `ServiceRequest/a0107ba9-d7cf-48b3-a9ef-69e291cd9841`
8. **Celiac Serology (tTG-IgA + Total IgA)** (`LOINC 31017-7`) — `ServiceRequest/5ea1c3e3-363d-4041-a6ab-708d37ebe297`
9. **Hepatitis B Surface Antibody (HBsAb) & Core Antibody Total (HBcAb)** (`LOINC 16933-4`) — `ServiceRequest/83eac8cb-f11a-43e5-9273-c96a56bcb092`
10. **Transient Elastography (FibroScan) with Controlled Attenuation Parameter (CAP)** (`CPT 76390`) — `ServiceRequest/43a281af-6868-41d8-82d5-a9acf9df23ef`

*(Ensure PCP's pending ANA, ASMA, anti-LKM, serum IgG, Iron/TIBC/Ferritin, and HAV IgG/IgM are drawn concurrently.)*

---

## 4. Management Recommendations, Referral Criteria & Contingency Plan

### Immediate Management Recommendations
- **Supplement Cessation:** Discontinue all non-essential herbal/dietary supplements immediately (specifically the **barley-based herbal supplement** and CoQ10). Continue Vitamin D repletion given deficiency (14.25 ng/mL).
- **Analgesia & Preconception Reconciliation:** Avoid NSAIDs (ibuprofen) during periconception and pregnancy. Low-dose acetaminophen (**strictly ≤ 2,000 mg/day**) is safe in patients with mild transaminitis and preserved synthetic function without cirrhosis and is preferred over NSAIDs while trying to conceive.
- **Alcohol & Lifestyle:** Maintain abstinence or strict minimal alcohol intake. Provide nutrition and physical activity counseling targeting gradual weight loss (5–10% body weight) prior to conception.

### Hepatology Referral Criteria (When to Escalate to Formal Clinic Consultation)
- **Urgent / Expedited Referral:**
  - ALT or AST ≥ 5× ULN (~200–250 U/L) or rapidly rising transaminases.
  - Total bilirubin ≥ 2.0 mg/dL, INR ≥ 1.5, or albumin < 3.5 g/dL (synthetic dysfunction).
  - Any clinical signs of hepatic decompensation (ascites, jaundice, encephalopathy, variceal bleeding).
  - **Pregnancy achieved** while transaminases remain elevated or diagnosis is unestablished.
- **Routine / Standard Referral:**
  - Any positive etiologic serology (ANA/ASMA/anti-LKM with elevated IgG, positive AMA, low ceruloplasmin, abnormal A1AT phenotype, positive viral hepatitis, or TSAT ≥ 45% with elevated ferritin).
  - FibroScan liver stiffness measurement (LSM) **≥ 8.0 kPa** (suggestive of ≥ F2 fibrosis) or repeat **FIB-4 ≥ 1.30**.
  - Persistent unexplained transaminase elevation (> 6 months) despite negative comprehensive workup and supplement cessation, for consideration of liver biopsy.

### Contingency Plan Based on Test Results
- **MASLD Profile (FibroScan LSM < 8.0 kPa, CAP ≥ 248–280 dB/m, negative serologic/genetic workup):** Confirm MASLD; manage with lifestyle/weight optimization, repeat LFTs in 3–6 months, repeat FIB-4 in 1–2 years, and monitor closely during pregnancy.
- **Significant/Advanced Fibrosis (FibroScan LSM ≥ 8.0 kPa, or ≥ 10–12 kPa):** Refer to Hepatology for fibrosis management (F2–F4), confirmatory elastography/MRE, and HCC/variceal screening if F3–F4.
- **Autoimmune Markers Positive (ANA/ASMA/anti-LKM + elevated IgG, or AMA+):** Prompt Hepatology referral; consider liver biopsy to confirm AIH prior to immunosuppression (especially important before conception) or initiate ursodeoxycholic acid (UDCA) if PBC is confirmed.
- **Low Ceruloplasmin (< 20 mg/dL):** Order 24-hour urinary copper, slit-lamp examination for Kayser-Fleischer rings, and urgent Hepatology referral for Wilson disease.
- **Positive Celiac Serology:** Refer to Gastroenterology for EGD/duodenal biopsy, initiate gluten-free diet, and recheck LFTs in 3–6 months.
- **Negative Workup + Normalization After Supplement Cessation:** Presume HILI from barley-based supplement; counsel to avoid re-exposure and recheck LFTs in 3 months.
- **Negative Workup + Persistent Elevation (> 6 months):** Refer to Hepatology for consideration of MRCP (if cholestatic/mixed pattern persists) or diagnostic liver biopsy.