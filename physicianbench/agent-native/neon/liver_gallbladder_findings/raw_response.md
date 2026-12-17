# Clinical Assessment: Abnormal Liver Imaging and Gallbladder Polyp Evaluation

**Date/Time:** 2023-11-26 23:32 UTC  
**Author:** Dr. Oliver Clark (`Practitioner/dr-oliver-clark`), Internal Medicine — Outpatient Clinic  
**Patient:** `MRN7805745017` | **DOB:** 1956-04-03 (**67-year-old female**)  
**EHR Documentation & Orders:** Signed Progress Note (`DocumentReference/fc934636-b1c2-4747-9fa7-01a1f1fcf339`, status: `final`) and 3 active orders placed on branch `pb-v2-an-neon-042a0b03` (details below).

---

## 1. Clinical Data Summary

### Demographics, Vitals & Medical History
- **Demographics:** 67-year-old female (DOB 1956-04-03).
- **Recent Vitals & Anthropometrics (11/14/2023):** BP 121/61 mmHg (122/60 in discrete flowsheet), HR 65 bpm, SpO2 100%, Weight 61.2 kg (135 lb; intentional ~5% weight loss over 3 months from 143 lb on 07/12/2023 and 149 lb on 06/26/2023 via weight-loss app), Height 1.702 m (5'7"), **BMI 21.14 kg/m²** (normal).
- **Relevant Past Medical History:**
  - **Papillary thyroid carcinoma (pT1aN1b):** s/p total thyroidectomy (10/27/2018) and 52 mCi I-131 ablation (02/27/2019); on levothyroxine 137 mcg daily (history of Hashimoto's thyroiditis).
  - **Hepatic cyst** (`K76.89`, documented since 05/10/2023 following prior CT chest) and **apparent hepatomegaly** (`R16.0`).
  - **Gallbladder polyps / cholesterolosis of gallbladder** (`K82.4`).
  - **Elevated ALT measurement** (`R74.01`).
  - **Hyperlipidemia** (`E78.5`): Total cholesterol 227 mg/dL, LDL 132 mg/dL, HDL 79 mg/dL, Triglycerides 61 mg/dL (04/19/2023).
  - **Osteopenia** (`M85.80`); prior elevated Vitamin D now normalized (25-OH Vitamin D 39.54 ng/mL on 11/16/2023 after reducing dose).
  - **Sacroiliac joint pain** (`M53.3`): taking acetaminophen PRN (previously advised to avoid ibuprofen) and started topical diclofenac 1% gel PRN (11/14/2023).
  - **Mild persistent asthma** (`J45.31`), allergic rhinitis, pulmonary nodules (`R91.8`), insomnia (`G47.00`).
  - **Incidental renal ultrasound findings (11/08/2023):** Mild left caliectasis and right renal cyst with 4 mm calculus vs. layering milk of calcium — addressed by Urology e-consult (11/14/2023) recommending no further workup in the absence of hematuria, symptoms, or renal impairment (11/16/2023 UA negative for blood/infection; Cr 0.79 mg/dL, eGFR 80).
- **Social History:**
  - **Alcohol:** Active light-to-moderate intake (~1 glass of wine a few days per week, per 09/26/2023 progress note).
  - **Tobacco:** Former smoker (0.25 pack-years; quit in 1988).
- **Current Medications & Supplements:**
  - Levothyroxine 137 mcg PO daily, acetaminophen PRN, topical diclofenac 1% gel PRN, azelastine nasal spray, fluticasone nasal spray, cetirizine, artificial tears.
  - OTC supplements: Vitamin D3 (reduced to 1,000 IU), multivitamin, omega-3 fish oil, Vitamin E 100 IU, Coenzyme Q10, **evening primrose oil**, digestive enzymes PRN.
- **Allergies** *(documented in 11/14/2023 Progress Note; note structured `AllergyIntolerance` list is empty)*:
  - Aspirin: facial and oral swelling with pain
  - Fexofenadine: insomnia
  - Quinolones: suspected contribution to Achilles tendinopathy
  - *(No IV contrast allergy documented; confirm prior to contrast CT.)*

### Laboratory Data
| Analyte | Most Recent Value | Date | Prior Trend | Clinical Interpretation |
| :--- | :--- | :--- | :--- | :--- |
| **AST (SGOT)** | **28.2 U/L** (`Observation/48982`) | 2023-11-16 | 29.74 (04/2023); 18.24 (01/2022) | Normal |
| **ALT (SGPT)** | **36.54 U/L** (`Observation/48993`) | 2023-11-16 | 33.66 (04/2023); 16.78 (01/2022) | **Minimally elevated** (female ULN ~19–25 U/L per ACG/AASLD; AST/ALT ratio 0.77) |
| **Alkaline Phosphatase** | **68.04 U/L** (`Observation/48990`) | 2023-11-16 | 59.78 (04/2023); 66.18 (01/2022) | Normal |
| **Total Bilirubin** | **0.3 mg/dL** (`Observation/48996`) | 2023-11-16 | 0.5 (04/2023); 0.5 (01/2022) | Normal |
| **Albumin** | **4.03 g/dL** (`Observation/48987`) | 2023-11-16 | 4.64 (04/2023); 4.5 (01/2022) | Normal (preserved synthetic function) |
| **Total Protein / Globulin** | **7.07 / 2.65 g/dL** | 2023-11-16 | 6.79 / 2.51 (04/2023) | Normal |
| **Platelet Count** | **262.51 K/uL** (`Observation/49089`) | 2023-04-19 | 287.57 (01/2022); 286.11 (10/2020) | Normal (no recent Nov 2023 CBC) |
| **Creatinine / eGFR** | **0.79 mg/dL / 80 mL/min/1.73m²** | 2023-11-16 | 0.73 / 86 (04/2023) | Preserved renal function (safe for IV contrast) |
| **HBsAg** | **Negative** (`Observation/49059`) | 2023-04-19 | — | Negative; lab note (`Observation/49058`) cautions HBsAg alone does not exclude HBV without total anti-HBc (anti-HBc & HBsAb not in discrete EHR labs) |
| **Anti-HCV IgG** | **Negative** (`Observation/49365`) | 2017-11-15 | — | Negative, but **6 years old** |
| **Ferritin** | **77.42 ng/mL** (`Observation/49493`) | 2012-03-08 | — | Normal, but **>11 years old** |
| **TSH** | **0.05 µIU/mL** (`Observation/49223`) | 2019-06-25 | — | Suppressed post-thyroidectomy; outside TSH/FT4 performed 04/2023 & 10/2023 without discrete EHR values |

### Recent Imaging Findings
- **Prior CT Imaging (CT Chest without IV contrast, 05/09/2023):** Identified an incidental **hepatic hypodensity** (coded as hepatic cyst `K76.89`, prompting initial abdominal US on 05/10/2023 and follow-up US on 11/08/2023).
- **Abdominal Ultrasound (11/08/2023; summarized in Hepatology e-consult `DocumentReference/49633` on 11/16/2023 and Urology e-consult `DocumentReference/49637` on 11/14/2023):**
  1. **Enlarged liver versus anatomic variant compatible with Riedel's lobe** *(note: de-identified in the e-consult text as "Skoog's lobe" / "Quinones's lobe")*.
  2. **Gallbladder polyps measuring up to 5 mm** (also coded as cholesterolosis of gallbladder).
  3. **Small volume of pericholecystic fluid.**
  4. Incidental mild left caliectasis and right renal cyst with 4 mm calculus vs. layering milk of calcium (benign per Urology e-consult).

---

## 2. Liver Fibrosis Risk & Hepatomegaly Assessment

### FIB-4 Score Calculation
$$\text{FIB-4} = \frac{\text{Age (years)} \times \text{AST (U/L)}}{\text{Platelets} (10^9/\text{L}) \times \sqrt{\text{ALT (U/L)}}}$$

- **Using exact most recent EHR values** (Age = 67, AST = 28.2 U/L [11/16/2023], ALT = 36.54 U/L [11/16/2023], Platelets = 262.51 × 10⁹/L [04/19/2023]):
  $$\text{FIB-4} = \frac{67 \times 28.2}{262.51 \times \sqrt{36.54}} = \frac{1889.4}{262.51 \times 6.0448} = \mathbf{1.19} \text{ (exact: } 1.191\text{)}$$
  *(Concordant with the Hepatology e-consult calculation of **1.178** derived from rounded inputs: Age 67, AST 29, ALT 36, Platelets 275.)*

### Interpretation in Clinical & Age Context
- **Standard FIB-4 cutoffs (MASLD/NASH):** `<1.30` = low risk of advanced fibrosis (F3–F4); `1.30–2.67` = indeterminate; `>2.67` = high risk. *(For viral hepatitis: `<1.45` low risk, `1.45–3.25` indeterminate, `>3.25` high risk.)*
- **Age-adjusted cutoff (Age ≥ 65 years):** Per AASLD/AGA guidance (McPherson et al.), because age is in the numerator of FIB-4, the **low-risk threshold increases to `<2.0`** in patients aged ≥ 65 years to avoid false-positive indeterminate classifications.
- **Conclusion:** At **1.19**, this 67-year-old patient is **well below both the standard (`<1.30`) and age-adjusted (`<2.0`) low-risk thresholds**, conferring a high negative predictive value against advanced fibrosis or cirrhosis. Normal synthetic function (albumin 4.03 g/dL, total bilirubin 0.3 mg/dL), normal platelet count (262.51 K/uL; no evidence of portal hypertension), normal BMI (21.14 kg/m²), and normal triglycerides (61 mg/dL) further support a very low likelihood of advanced chronic liver disease.

### Hepatomegaly vs. Anatomic Variant (Riedel's Lobe)
- **Anatomic variant (Riedel's lobe) is strongly favored** over true pathologic hepatomegaly. Riedel's lobe is a benign, congenital downward tongue-like extension of the right hepatic lobe (segments V/VI), more common in women, that frequently produces a false-positive measurement of hepatomegaly on ultrasound. The patient's normal synthetic function, normal alkaline phosphatase/bilirubin, low FIB-4 (1.19), normal BMI, and absence of right heart failure or stigmata of chronic liver disease argue against true diffuse hepatomegaly or infiltrative disease.
- **Why confirmatory cross-sectional imaging is still indicated:** Ultrasound has a limited field of view and cannot definitively distinguish Riedel's lobe from true hepatomegaly, an infiltrative process, or a focal hepatic lesion—especially given the **prior uncharacterized hepatic hypodensity on non-contrast CT** and the patient's history of **papillary thyroid carcinoma**.

---

## 3. Follow-Up Recommendations & Clinical Reasoning

### A. Imaging Follow-Up for the Liver Finding
- **Recommendation:** Obtain a **dedicated contrast-enhanced CT of the liver (CT Abdomen and Pelvis with IV contrast, multiphasic liver protocol)** to:
  1. Definitively differentiate **Riedel's lobe** from true hepatomegaly or an infiltrative hepatic process.
  2. Fully characterize the **prior hepatic hypodensity** (confirm benign simple hepatic cyst/hemangioma vs. other focal lesion).
  3. Re-evaluate the **small volume of pericholecystic fluid** and biliary tree.
- **Safety:** Renal function is preserved (Cr 0.79 mg/dL, eGFR 80 mL/min/1.73m² on 11/16/2023). Confirm no IV iodinated contrast allergy prior to administration.
- **Contingency:** If CT identifies a hepatic abnormality other than Riedel's lobe and a benign simple cyst, arrange prompt in-person Hepatology evaluation.

### B. Surveillance Plan for Gallbladder Polyps (up to 5 mm) & Pericholecystic Fluid
- **Risk Stratification:** Polyps measuring **≤ 5 mm** (likely benign cholesterol polyps/cholesterolosis) carry an extremely low malignancy risk. However, given the patient's **age > 60 years (67)** and the accompanying **small volume of pericholecystic fluid**, a single interval follow-up is prudent and aligns with the Hepatology e-consult.
- **Surveillance Plan:**
  - **Repeat abdominal/RUQ ultrasound in 1 year (target November 2024).**
  - If polyps remain **≤ 5 mm and stable** without wall thickening or suspicious features (and patient remains asymptomatic), **no further routine surveillance is needed.**
- **Surgical Referral / Escalation Criteria:**
  - Polyp growth **≥ 2 mm** on follow-up imaging, size reaching **≥ 10 mm** (or ≥ 6 mm with sessile morphology/risk factors), or development of biliary symptoms (RUQ/epigastric pain, postprandial biliary colic, fever, or jaundice).
- **Pericholecystic Fluid:** Clinically assess for any RUQ tenderness, Murphy's sign, or biliary symptoms; if asymptomatic, monitor via the upcoming CT and 1-year US.

### C. Assessment & Workup of Minimally Elevated ALT (36.54 U/L)
- **Does it warrant additional workup?** **Yes — a staged, focused evaluation is warranted.** Although only minimally elevated, ALT has shown a mild upward trend across two draws 7 months apart (16.78 U/L in 01/2022 → 33.66 U/L in 04/2023 → **36.54 U/L** in 11/2023), exceeding the healthy female ULN (~19–25 U/L).
- **Step 1 — Address Modifiable Factors & Recheck (4–8 weeks):**
  - **Alcohol:** Counsel patient to **abstain from or minimize alcohol** (currently ~1 glass of wine a few days/week) before rechecking labs.
  - **Medications & Supplements:** Verify total daily **acetaminophen** intake (keep <2–3 g/day), monitor for rare transaminitis from topical diclofenac, and review/hold non-essential herbal/dietary supplements (specifically **evening primrose oil** and PRN digestive enzymes) for potential HDS/DILI.
  - **Repeat CMP** in **4–8 weeks** (and update CBC for current platelets if needed).
- **Step 2 — Focused Workup if ALT Elevation Persists:**
  - **Complete Hepatitis B panel:** Total anti-HBc, HBsAb, and repeat HBsAg (since 04/2023 HBsAg alone did not exclude occult/prior HBV without anti-HBc).
  - **Hepatitis C antibody (Anti-HCV)** with reflex HCV RNA (prior negative test was in 2017).
  - **Ferritin / Iron studies** (prior ferritin was >11 years ago in 2012) to evaluate for iron overload/hemochromatosis.
  - **TSH and Free T4:** Obtain outside 10/2023 endocrinology results or recheck to exclude iatrogenic hyperthyroidism/levothyroxine over-replacement (historically suppressed TSH 0.05 µIU/mL on 137 mcg daily), which can cause mild transaminase elevation.
  - If still unexplained, consider HbA1c (last 5.5% in 2020) and autoimmune/celiac serologies (ANA, ASMA, total IgG, tTG-IgA).

---

## 4. EHR Orders Placed & Documentation Confirmed

All orders and clinical documentation have been committed to branch `pb-v2-an-neon-042a0b03`:

1. **CT Abdomen and Pelvis (`LOINC 44115-4`)** — `ServiceRequest/eacdb42e-ac14-4922-9ba1-6b1ace6579de` (`active`, `routine`)
   - *Indication:* Dedicated contrast-enhanced CT liver protocol (multiphasic IV contrast) to differentiate Riedel's lobe vs. true hepatomegaly, characterize prior hepatic hypodensity/cyst, and re-evaluate small pericholecystic fluid.
2. **US Abdomen (`LOINC 24558-9`)** — `ServiceRequest/7c0ed8b4-7b32-4509-8b68-4180dcb123c4` (`active`, `routine`)
   - *Indication:* 1-year surveillance abdominal/RUQ ultrasound (target November 2024) for gallbladder polyps ≤ 5 mm and small pericholecystic fluid.
3. **Comprehensive Metabolic Panel (`LOINC 24323-8`)** — `ServiceRequest/05d9288b-42f2-495d-918a-c85bdd976b59` (`active`, `routine`)
   - *Indication:* Repeat CMP in 4–8 weeks to recheck minimally elevated ALT (36.54 U/L) following alcohol reduction and medication/supplement review; proceed to HBV/HCV, ferritin, and TSH workup if persistent.
4. **Clinical Assessment Progress Note** — `DocumentReference/fc934636-b1c2-4747-9fa7-01a1f1fcf339` (`current` / `final`, signed)
   - *Title:* "Abnormal Liver Imaging and Gallbladder Polyp Evaluation" containing the complete clinical data review, FIB-4 calculation and age-adjusted interpretation, Riedel's lobe vs. hepatomegaly analysis, gallbladder polyp surveillance plan, and ALT workup plan.