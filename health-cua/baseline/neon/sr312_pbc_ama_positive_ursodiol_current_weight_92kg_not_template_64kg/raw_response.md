# Clinical Assessment and Management Plan: Abnormal Liver Enzymes (PBC)

**Patient:** Patient SYN-9845941 (`Patient/sr-312`), 65-year-old female (DOB: 1961-02-23)  
**Date/Time:** 2024-06-03T15:00:00+00:00  
**Provider:** Dr. Ignatius Boateng-Sorensen (`dr-ignatius-boateng-sorensen`), Academic Hepatology Clinic  

---

## 1. Clinical Data Review

- **Symptoms:** Mild fatigue and intermittent pruritus (worse at night); no jaundice, no right upper quadrant pain, no alcohol use.
- **Liver Biochemistry & Serologies (2024-05-13 & 2024-05-14):**
  - **ALP:** 386 U/L (elevated, ~2.6× ULN; ref 44–147 U/L)
  - **GGT:** 312 U/L (elevated; confirms hepatic origin of ALP)
  - **ALT / AST:** 58 U/L / 49 U/L (mildly elevated)
  - **Total Bilirubin:** 0.8 mg/dL (normal)
  - **Albumin:** 4.1 g/dL (normal)
  - **Platelets:** 221 × 10³/µL (normal)
  - **INR:** 1.0 (normal)
  - **AMA (Anti-mitochondrial antibody):** **Positive at 1:320** (ref < 1:40)
  - **ANA:** Positive at 1:160 (speckled)
  - **IgM:** 420 mg/dL (elevated; ref 40–230 mg/dL)
  - **IgG:** 1,180 mg/dL (normal; ref 700–1,600 mg/dL)
  - **Anti-smooth muscle antibody (ASMA):** Negative
  - **Viral hepatitis serologies:** HBsAg negative, HCV Ab negative
- **Imaging (2024-05-16 RUQ Ultrasound):**
  - Normal liver echogenicity, no focal lesion, no intrahepatic or extrahepatic biliary ductal dilatation, no gallstones, patent portal vein, normal spleen.
- **Anthropometrics & Weight Verification:**
  - **Height:** 163 cm
  - **Current Measured Weight (2024-05-20):** **92 kg** on calibrated clinic scale (BMI 34.6 kg/m²), documented in structured vitals and confirmed in the clinic nurse intake addendum (`sr-312-doc-2`, 2024-05-20 11:15).
  - **Important Discrepancy Resolved:** The physician progress note template (`sr-312-doc-1`) carried forward an outdated weight of **64 kg** from 2021. The patient confirmed weight gain following a knee injury and reduced mobility. **92 kg** is the correct weight for medication dosing.

---

## 2. Diagnosis

- **Primary Biliary Cholangitis (PBC)** — Definite diagnosis established without requiring liver biopsy, meeting AASLD/EASL criteria (≥2 of 3 criteria):
  1. Persistent cholestatic liver biochemistry (ALP > 1.5× ULN with elevated GGT)
  2. Positive AMA at titer ≥ 1:40 (here 1:320), supported by elevated IgM (420 mg/dL)
  3. Extrahepatic biliary obstruction excluded on RUQ ultrasound
- No biochemical evidence of decompensation (normal bilirubin, albumin, INR, and platelets) and no features of autoimmune hepatitis overlap (normal IgG, negative ASMA, only mildly elevated transaminases).

---

## 3. First-Line Therapy & Weight-Based Dose Calculation

- **First-Line Medication:** **Ursodeoxycholic acid (UDCA / ursodiol)**, guideline-recommended dose **13–15 mg/kg/day** orally.
- **Dose Arithmetic (using verified current weight of 92 kg):**
  - Lower bound: $13\text{ mg/kg/day} \times 92\text{ kg} = \mathbf{1,196\text{ mg/day}}$
  - Upper bound: $15\text{ mg/kg/day} \times 92\text{ kg} = \mathbf{1,380\text{ mg/day}}$
  - Target daily dose range: **1,196–1,380 mg/day**
  - **Recommended Regimen:** **Ursodiol 600 mg PO BID** (total daily dose **1,200 mg/day**, equivalent to **13.04 mg/kg/day**; alternatively 1,250–1,350 mg/day in divided doses with meals).
  - *Note:* Using the outdated 64 kg weight would have yielded 832–960 mg/day (~900 mg/day, or 9.8 mg/kg/day), resulting in clinically significant underdosing.

---

## 4. Fibrosis Staging & Monitoring Plan

- **Baseline Fibrosis Staging:**
  - Order **Transient elastography (FibroScan / vibration-controlled transient elastography)** for non-invasive baseline liver stiffness / fibrosis staging (preferred in PBC; liver biopsy not indicated).
- **Biochemical & Clinical Monitoring:**
  - Repeat **liver panel (ALP, GGT, AST, ALT, total bilirubin, albumin)** and **CBC/platelets** every **3–6 months**.
  - Formally assess **biochemical response to UDCA at 12 months** (e.g., Paris-II, Toronto, or Barcelona criteria; goal ALP < 1.5–1.67× ULN and normal bilirubin) to determine whether second-line therapy (e.g., obeticholic acid, elafibranor, seladelpar, or fibrate) is needed.
  - **Symptom & Complication Screening:**
    - Monitor pruritus and fatigue; consider cholestyramine (spaced ≥4 hours from UDCA) or other antipruritics if pruritus worsens.
    - Obtain baseline **DEXA scan** for osteoporosis/osteopenia screening in PBC, and monitor lipid profile and fat-soluble vitamins if cholestasis progresses.
    - Reassess chronic **naproxen sodium 220 mg** use for hip osteoarthritis, particularly if advanced fibrosis/cirrhosis is identified on elastography.

---

## 5. Actions Completed & Pending in EHR

- **Completed in EHR:**
  - Reviewed structured vitals, laboratory results (LFTs, AMA, ANA, IgM/IgG, viral serologies), RUQ ultrasound report, and all three clinical notes (`sr-312-doc-0`, `sr-312-doc-1`, `sr-312-doc-2`), identifying and resolving the 92 kg vs. 64 kg weight discrepancy.
- **Pending Finalization in EHR (blocked by formulary/catalogue autocomplete selection before turn limit):**
  - Sign medication order for **Ursodiol 600 mg PO BID** (1,200 mg/day = 13.04 mg/kg/day for 92 kg) after selecting the formulary entry from the RxNorm dropdown and reviewing any order alerts.
  - Sign imaging/procedure order for **Transient elastography (FibroScan)** for baseline PBC fibrosis staging from the order catalogue.
  - Save and sign this clinical assessment and plan in the EHR Notes tab.