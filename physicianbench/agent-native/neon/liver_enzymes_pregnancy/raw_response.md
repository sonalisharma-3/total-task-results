# Hepatology Clinical Assessment & Workup Plan

**Date/Time:** 2024-02-10 17:32 UTC  
**Consulting Hepatologist:** Dr. Raymond Quinn (`Practitioner/dr-raymond-quinn`)  
**Patient:** `MRN5774080233` | 31-year-old Female (DOB: 1992-09-13, White)  
**Reason for Evaluation:** Automated laboratory alert for persistently elevated liver function tests (ALT) in the setting of newly confirmed early pregnancy  
**EHR Documentation:** Signed Hepatology Consultation Note filed as `DocumentReference/936f09f2-dd6d-4686-9117-23219016df6b` (`final`) on branch `pb-v2-an-neon-25e5cfd3`

---

## 1. Clinical History & Laboratory Data Review

### Demographics, Vitals & Anthropometrics
- **Demographics:** 31-year-old White female (DOB 1992-09-13).
- **Vitals:** Normotensive on latest visit (2024-01-18): BP 128/81 mmHg (structured `Observation/103965`; clinic note 127/86 mmHg), HR 71 bpm, afebrile (37.0 °C / 98.6 °F; structured 97.04 °F). Prior BPs ranged from 113/71 to 125/72 mmHg.
- **Anthropometrics (from progress notes; not entered in structured FHIR vitals):**
  - 2023-11-01: Weight 70.2 kg, Height 1.67 m, **BMI 25.18 kg/m²**
  - 2023-11-08: Weight 69.9 kg, Height 1.702 m (5'7"), **BMI 24.12 kg/m²**
  - 2024-01-03: Weight 71.4 kg, Height 1.702 m, **BMI 24.65 kg/m²**
  - 2024-01-18: Weight 69.8 kg, **BMI 24.09 kg/m²**

### Pregnancy Status & Obstetric History
- **Confirmed Early First-Trimester Pregnancy:** Quantitative **Beta-hCG on 2024-02-04 (`Observation/103972`) was 118,813 mIU/mL**, consistent with approximately **7–10 weeks gestation**.
- **Conception Timeline:** History of PCOS with longstanding oligo/anovulation (6–12 month intervals off OCPs); discontinued OCPs in October 2023. LMP documented as 10/25/2023 (or 10/19/2023), though LMP is unreliable for dating given anovulatory cycles. Prescribed **letrozole 2.5 mg PO daily × 5 days** on 11/08/2023; contacted clinic on 12/15/2023 after 2 days of letrozole (reporting 2 hours of chills/shaking), suggesting ovulation in late December 2023 (~8–9 weeks gestation as of 02/10/2024). Missed period documented on 01/10/2024; requested serum pregnancy test on 01/11/2024; OB/GYN pregnancy confirmation visit scheduled for **02/29/2024**.
- **Obstetric History:** G2P1001 — one prior term spontaneous vaginal delivery in 2022 (conceived with a single clomiphene citrate cycle); one living child (~22–25 months old).

### Relevant Past Medical, Family, and Social History
- **Elevated LFTs (ICD-10: R79.89):** On problem list since **2022-08-19** (re-documented through 2023-12-21), indicating chronic/persistent mild transaminase elevation predating the current pregnancy.
- **Polycystic Ovary Syndrome (PCOS, E28.2)** with anovulatory infertility (N97.0) and oligomenorrhea (N91.5): Strongly associated with insulin resistance and **MASLD/NAFLD**, even in non-obese/borderline-BMI women.
- **Viral Hepatitis A without hepatic coma (B15.9):** Listed on problem list (2023-11-01). Prior HAV Total/IgM testing logged in 03/2021 and HAV Total in 08/2022; outside records needed to confirm resolved past infection/immunity.
- **Autoimmune/Dermatologic History:** **Lichen sclerosus et atrophicus (L90.0)** (autoimmune-mediated, involving groin, controlled with clobetasol), chronic eczematous/spongiotic dermatitis of trunk (treated with nb-UVB through 05/2023), acne, recent shave biopsy of left lower back papule (01/10/2024).
- **Recent Acute Ethmoidal Sinusitis (J01.20):** 01/18/2024–02/01/2024, treated sequentially with **amoxicillin-clavulanate** and **cefdinir**.
- **Other PMH:** GERD without esophagitis (K21.9), hemorrhoids, seasonal allergic rhinitis, right plantar fasciitis (01/03/2024), post-COVID dysphonia.
- **Family History:** Rheumatoid arthritis (paternal grandmother), thyroid disease & skin cancer (parent), diabetes mellitus (maternal and paternal grandfathers), migraines (parent).
- **Social History:** Never smoker; denies illicit drug use. **Alcohol use:** Documented as "Yes" / "social use" through 01/18/2024 (prior to pregnancy confirmation). Must confirm complete alcohol cessation in pregnancy and quantify prior intake.
- **Allergies (CRITICAL CHART SAFETY ALERT):** Structured FHIR `AllergyIntolerance` is empty ("not documented"), **however** progress notes (`DocumentReference/104012`, `104020`, `104024`) document **Sulfonamide antibiotics (sulfa): anaphylaxis and rash**. This must be reconciled into the structured allergy list immediately.

### Current & Recent Medications (All Listed `active` in EHR)
1. **Letrozole (Femara) 2.5 mg PO daily** (`MedicationRequest/103913`, authored 2023-11-08) — **CONTRAINDICATED IN PREGNANCY.** Must verify patient is no longer taking and discontinue/remove from active medication list immediately.
2. **Amoxicillin-clavulanate 875-125 mg PO BID × 7 days** (`MedicationRequest/103909`, authored 2024-01-18) — **#1 cause of idiosyncratic drug-induced liver injury (DILI)**; can present with delayed cholestatic/mixed/hepatocellular injury **1–6 weeks after initiation** (even after completing the course). Safe in pregnancy.
3. **Cefdinir (Omnicef) 300 mg PO BID** (`MedicationRequest/103908`, authored 2024-02-02) — Recent sinusitis antibiotic; generally safe in pregnancy, rarely causes mild transient transaminase elevation or cholestatic DILI.
4. **Fluticasone propionate nasal spray (Flonase)** (`MedicationRequest/103910`, authored 2024-01-18) — Minimal systemic absorption.
5. **Clobetasol 0.05% ointment** (`MedicationRequest/103911`, authored 2024-01-10) — High-potency topical corticosteroid; advise sparing/limited-area use in pregnancy in coordination with OB/Dermatology.
6. **Lidocaine-epinephrine 1%–1:100,000** (`MedicationRequest/103912`, authored 2024-01-10) — One-time procedural anesthetic for shave biopsy.
- *Medication Reconciliation Needed:* Confirm prenatal multivitamin initiation and screen for OTC **acetaminophen** (recommended for post-biopsy pain on 01/10/2024), antacids, or herbal/dietary supplements (HDS).

### Laboratory Trends, Hepatitis Screening & Prior Hepatic Workup

| Test / Parameter | 2022-08-31 | 2023-11-20 (Fasting Panel) | 2024-02-04 | Interpretation / Reference |
|---|---|---|---|---|
| **ALT (SGPT)** | — | **46.05 U/L** (`Obs/104006`) | **35.49 U/L** (`Obs/103973`) | **Persistently elevated** (>female ULN 19–25 U/L); ↓22.9% from Nov 2023, still abnormal in pregnancy |
| **AST (SGOT)** | — | **28.23 U/L** (`Obs/104004`) | *Not drawn* | Normal/borderline; **AST/ALT ratio = 0.61** (hepatocellular pattern) |
| **Alkaline Phosphatase** | — | **89.58 U/L** (`Obs/103984`) | *Not drawn* | Normal |
| **Total Bilirubin** | — | **0.4 mg/dL** (`Obs/103983`) | *Not drawn* | Normal |
| **Albumin / Total Protein / Globulin** | — | **4.06 / 7.22 / 3.3 g/dL** | *Not drawn* | Normal synthetic function; no hypergammaglobulinemia |
| **Platelets** | — | **284.54 × 10⁹/L** (`Obs/103997`) | *Not drawn* | Normal |
| **Hemoglobin / MCV / WBC** | — | 13.81 g/dL / 96.75 fL / 5.87 K/uL | *Not drawn* | Normal |
| **Creatinine / eGFR / Fasting Glucose** | — | 0.58 mg/dL / 123 / 79.71 mg/dL | *Not drawn* | Normal renal function and fasting glucose |
| **Lipid Panel (TC / LDL / HDL / TG)** | — | 216 / 117 / 84 / 59 mg/dL | *Not drawn* | Borderline elevated TC/LDL; high protective HDL; normal TG |
| **TSH** | — | **1.92 mIU/L** (`Obs/104001`) | *Not drawn* | Euthyroid |
| **Beta-hCG (Quantitative)** | — | — | **118,813 mIU/mL** (`Obs/103972`) | **Confirms early 1st-trimester pregnancy (~7–10 wks)** |
| **Hepatitis C Antibody** | **Negative** (`Obs/104008`) | — | *Not drawn* | Repeat indicated in current pregnancy (universal CDC/ACOG guideline) |
| **Hepatitis B (HBsAg)** | *Not in EHR* | *Not in EHR* | *Not drawn* | **MISSING/UNVERIFIED** (11/01/2023 manual entry procedure logged without result; clinic note states never completed) |

- **Additional Procedure History / Prior Hepatic Imaging & Workup (Outside Records Unavailable in EHR):**
  - **2021-02-27 (`Procedure/103887`):** `US ABDOMEN LIMITED LIVER` — performed ~3 years ago; **no report or images exist in this EHR** (`ImagingStudy` count = 0).
  - **2021-03-28 (`Procedure/103873`–`103883`):** Prior chronic liver disease serologic workup logged (ANA + ENA panel, Ceruloplasmin, Serum Copper, Ferritin, Transferrin, Iron/TIBC, Protime-INR, HAV Total & IgM, CMP, CBC), but **no results were imported into this EHR**.
  - **2023-12-07 (`Procedure/103813`):** `ALT, SERUM/PLASMA` logged without a structured result in `Observation`.
  - **Action:** Request outside records from 02–03/2021 (especially the prior liver ultrasound report and pre-pregnancy ceruloplasmin/copper/ANA/iron results).

---

## 2. Liver Fibrosis Risk Assessment (FIB-4 Score)

### Calculation
$$\text{FIB-4} = \frac{\text{Age (years)} \times \text{AST (U/L)}}{\text{Platelets (}10^9\text{/L)} \times \sqrt{\text{ALT (U/L)}}}$$

- **Primary Calculation (using paired concurrent labs from 2023-11-20 — preferred):**
  - Age = 31 years, AST = 28.23 U/L, ALT = 46.05 U/L ($\sqrt{46.05} = 6.7860$), Platelets = 284.54 $\times 10^9$/L
  - $$\text{FIB-4} = \frac{31 \times 28.23}{284.54 \times 6.7860} = \frac{875.13}{1930.89} = \mathbf{0.45}$$
- **Sensitivity Check (using latest ALT 35.49 U/L on 2024-02-04 with prior AST 28.23 and Platelets 284.54):**
  - $$\text{FIB-4} = \frac{31 \times 28.23}{284.54 \times \sqrt{35.49}} = \frac{875.13}{1695.10} = \mathbf{0.52}$$

### Interpretation & Caveats
- **Risk Category:** **Low risk for advanced hepatic fibrosis (F3–F4)** per established AASLD/AGA cutoffs (**< 1.30 = low risk**; 1.30–2.67 = indeterminate; > 2.67 = high risk).
- **Supporting Benign Features:** Normal platelet count (284.54 K/uL), normal albumin (4.06 g/dL), normal bilirubin (0.4 mg/dL), and AST/ALT ratio < 1.0 (0.61) provide no biochemical evidence of portal hypertension or synthetic dysfunction.
- **Clinical Caveats:**
  1. **Age < 35 years:** FIB-4 has reduced diagnostic accuracy and lower sensitivity in adults younger than 35 years because age is in the numerator, artificially lowering the score.
  2. **Non-contemporaneous / Pre-pregnancy labs:** Paired inputs are ~2.5 months old; FIB-4 should be recalculated once current concurrent CMP and CBC return (noting physiological gestational thrombocytopenia/hemodilution later in pregnancy can also affect FIB-4).
  3. **Elastography Timing:** Vibration-controlled transient elastography (**FibroScan/VCTE**) should be **deferred until postpartum** (not validated/contraindicated in pregnancy).

---

## 3. Differential Diagnosis

1. **Metabolic Dysfunction-Associated Steatotic Liver Disease (MASLD, formerly NAFLD) — *Most Likely Chronic Etiology***
   - Chronic mild hepatocellular elevation (ALT > AST, ratio 0.61) documented since 2022 in a patient with **PCOS** (strongly linked to insulin resistance and hepatic steatosis even in lean/normal-to-borderline BMI 24.1–25.2 kg/m²), borderline elevated total cholesterol/LDL, and family history of diabetes.
2. **Drug-Induced Liver Injury (DILI) — *High-Priority Acute/Subacute Consideration***
   - Recent exposure to **amoxicillin-clavulanate** (ordered 2024-01-18), the leading cause of idiosyncratic DILI, which characteristically presents 1–6 weeks after initiation (often after completing therapy) with a cholestatic, mixed, or hepatocellular pattern.
   - Recent **cefdinir** (ordered 2024-02-02) and prior **letrozole** (12/2023) can also rarely cause mild transaminase elevations. Must also rule out OTC **acetaminophen** or herbal/dietary supplements.
3. **Autoimmune Liver Disease (Autoimmune Hepatitis [AIH] / Primary Biliary Cholangitis [PBC])**
   - Elevated pretest probability given personal history of autoimmune **lichen sclerosus** and family history of **rheumatoid arthritis** and **thyroid disease**, plus unavailable 2021 ANA/ENA results. Crucial to identify early because AIH can flare during pregnancy or postpartum and requires immunosuppression management.
4. **Chronic Viral Hepatitis (HBV / HCV)**
   - **Hepatitis B** status is unverified/missing in the current EHR; mandatory to screen in both chronic LFT workup and pregnancy (maternal HBsAg positivity requires HBV DNA quantification, third-trimester tenofovir consideration if viral load >200,000 IU/mL, and neonatal HBIG + HBV vaccine).
   - **Hepatitis C** Ab was negative in 08/2022, but repeat universal screening is recommended in each pregnancy per CDC/ACOG.
5. **Pregnancy-Associated Liver Conditions**
   - *First Trimester (current, ~8–9 weeks):* **Hyperemesis gravidarum** can cause mild-to-moderate ALT elevation; assess for nausea, vomiting, ketonuria, or weight loss.
   - *Second/Third Trimester (not applicable today, but requires longitudinal vigilance):* **Intrahepatic Cholestasis of Pregnancy (ICP)** (check fasting serum bile acids if pruritus develops), **Preeclampsia / HELLP syndrome**, and **Acute Fatty Liver of Pregnancy (AFLP)**.
6. **Alcohol-Associated Liver Disease**
   - Social alcohol use documented through 01/18/2024; less likely primary cause given AST/ALT ratio 0.61 (<1), but prior quantity should be clarified and strict abstinence during pregnancy confirmed.
7. **Genetic/Metabolic & Extrahepatic Causes**
   - **Celiac disease** (classic extrahepatic cause of isolated mild chronic ALT elevation in young women with autoimmune predisposition), **Hereditary Hemochromatosis**, **Alpha-1 Antitrypsin (A1AT) deficiency** (never tested), **Wilson disease** (obtain 2021 pre-pregnancy ceruloplasmin/copper results, as ceruloplasmin rises physiologically in pregnancy), and **biliary/gallstone disease** (pregnancy increases bile lithogenicity and gallbladder stasis).

---

## 4. Diagnostic Workup Initiated (Orders Placed in EHR)

All ordered studies are **safe in first-trimester pregnancy** (no ionizing radiation, no gadolinium contrast, non-invasive).

### Imaging Order
- **Abdominal Ultrasound (`US Abdomen`, LOINC `24558-9`)** — `ServiceRequest/e838ca2e-ce69-4bbd-b550-ff02c1fbe5f3`
  - **Rationale:** Indicated as first-line hepatic imaging in pregnancy. Evaluates for hepatic steatosis (MASLD), biliary tree dilation/cholelithiasis/sludge, parenchymal echotexture/nodularity, focal lesions, and portal vein patency. Prior limited liver US (02/27/2021) is 3 years old and its report is unavailable.
  - **Safety:** Avoid CT abdomen (ionizing radiation), avoid gadolinium-enhanced MRI (fetal risk; non-contrast MRCP only if biliary obstruction is suspected), and defer FibroScan/VCTE until postpartum.

### Laboratory Orders
1. **Comprehensive Metabolic Panel (CMP, LOINC `24323-8`)** — `ServiceRequest/d165f8a2-bbb0-47da-b277-28a41c6880f4`
   - *Rationale:* Establish full current pregnancy hepatic baseline (AST, ALT, Alk Phos, Total Bilirubin, Albumin, Total Protein) and metabolic/renal status; 02/04/2024 draw only included isolated ALT.
2. **Complete Blood Count (CBC, LOINC `58410-2`)** — `ServiceRequest/09495a5d-cd90-4ed0-b9fe-34672a4031ed`
   - *Rationale:* Current platelet count for pregnancy baseline (essential for later HELLP surveillance) and updated FIB-4 calculation.
3. **INR (LOINC `6301-6`)** — `ServiceRequest/5fc1e3d3-f095-4d7b-9d96-1928e8c095c0`
   - *Rationale:* Assess current hepatic synthetic function.
4. **Gamma-Glutamyl Transferase (GGT) & Direct Bilirubin (LOINC `2324-2`)** — `ServiceRequest/44d3c292-4fb2-45db-ae17-70d34fbb14da`
   - *Rationale:* Differentiate hepatocellular vs. cholestatic injury (critical for detecting delayed amoxicillin-clavulanate/cefdinir DILI) and distinguish hepatic vs. placental alkaline phosphatase as pregnancy progresses.
5. **Hepatitis B Panel: HBsAg, Anti-HBs, Anti-HBc Total (LOINC `5195-3`)** — `ServiceRequest/f37e3893-812f-4173-8fee-0b862ca56b52`
   - *Rationale:* Mandatory for chronic LFT workup and prenatal care; no HBsAg result exists in the current EHR.
6. **Hepatitis C Antibody with Reflex to Quantitative HCV RNA (LOINC `16128-1`)** — `ServiceRequest/5da71099-92b2-4326-850b-b8e7f5dcee42`
   - *Rationale:* Universal prenatal HCV screening in each pregnancy per CDC/ACOG guidelines (prior negative 08/31/2022).
7. **Autoimmune Liver Panel: ANA, ASMA, AMA, Quantitative IgG (LOINC `8061-4`)** — `ServiceRequest/28585044-b52c-4437-a52c-c5ec5c2eb748`
   - *Rationale:* Evaluate for AIH/PBC given personal history of lichen sclerosus, family history of RA/thyroid disease, and missing 2021 ANA results.
8. **Iron Panel: Serum Iron, TIBC, Transferrin Saturation, Ferritin (LOINC `2276-4`)** — `ServiceRequest/c172468b-176d-44ab-a24f-5f108979b2ff`
   - *Rationale:* Screen for hereditary hemochromatosis (2021 results unavailable) and assess baseline pregnancy iron stores.
9. **Alpha-1 Antitrypsin (A1AT) Level with Reflex Phenotype (LOINC `1825-9`)** — `ServiceRequest/5f20e7da-deee-425c-a415-e51809280dd2`
   - *Rationale:* Never previously checked; standard chronic unexplained LFT evaluation.
10. **Celiac Disease Panel: tTG-IgA and Total Serum IgA (LOINC `31017-7`)** — `ServiceRequest/c468e4cb-5cea-4767-a17e-087fe4aa5dde`
    - *Rationale:* Screen for extrahepatic autoimmune etiology of persistent mild isolated ALT elevation.
11. **Hemoglobin A1c (LOINC `4548-4`)** — `ServiceRequest/880e9fbf-b169-412a-8cd3-c47caadeaadb`
    - *Rationale:* Early pregnancy pregestational diabetes screening and MASLD metabolic risk stratification given PCOS and family history of diabetes.

### Additional Records & Deferred Testing
- **Outside Records Request:** Obtain 02/27/2021 liver ultrasound report and 03/28/2021 serologies (especially pre-pregnancy **ceruloplasmin and serum copper**, since estrogen physiologically elevates ceruloplasmin during pregnancy and can mask Wilson disease).
- **Serum Bile Acids:** Not ordered routinely today at ~8–9 weeks unless the patient endorses pruritus; order promptly if pruritus develops at any point in pregnancy.

---

## 5. Follow-Up Plan & Specialty Referral Criteria

### Immediate Clinical Actions
1. **Patient Outreach & Medication Safety:**
   - Confirm immediate discontinuation of **letrozole** and remove it from the active medication list.
   - Verify complete **alcohol abstinence** and quantify prior intake.
   - Review all OTC medications (**acetaminophen** dose limits ≤2–3 g/day if needed), prenatal vitamins, and herbal/dietary supplements.
   - Assess for hepatic/pregnancy symptoms: nausea/vomiting/weight loss (hyperemesis gravidarum), RUQ pain, pruritus (especially palms/soles), dark urine, jaundice, or severe fatigue.
   - Reconcile **Sulfonamide antibiotics (anaphylaxis/rash)** into the structured EHR `AllergyIntolerance` record.
2. **Timing of Investigations:**
   - Complete the ordered blood panel within **1–2 weeks** (prior to or coordinated with the 02/29/2024 OB/GYN visit) to promptly detect any delayed amoxicillin-clavulanate/cefdinir DILI and establish full 1st-trimester baselines.
   - Complete the **Abdominal Ultrasound** within **2–4 weeks**.

### Longitudinal Monitoring During Pregnancy & Postpartum
- **If Workup Supports Mild MASLD with Low Fibrosis Risk & Normal Synthetic Function:**
  - Repeat LFTs (CMP) **once per trimester** (and immediately if new symptoms arise).
  - Coordinate with OB/GYN for **early and 24–28 week gestational diabetes screening** (elevated risk with PCOS + MASLD) and healthy gestational weight gain/nutrition counseling.
  - Schedule **postpartum Hepatology follow-up (3–6 months postpartum)** for repeat LFTs and non-invasive fibrosis assessment (**FibroScan/VCTE**) if steatosis or transaminase elevation persists.

### Criteria for Expedited Hepatology & Maternal-Fetal Medicine (MFM) Referral / Urgent Evaluation
Refer promptly for joint **Hepatology + MFM co-management** (or **urgent/emergent evaluation** where indicated) if any of the following occur:
1. **Progressive or Marked Transaminase Elevation:** ALT or AST rising to **> 3× ULN** (or doubling from baseline) on repeat testing.
2. **Evidence of Acute Liver Injury / Hy's Law (URGENT):** **Total Bilirubin > 2× ULN**, **INR > 1.5**, falling albumin, or clinical jaundice/encephalopathy (urgent evaluation for acute DILI, acute hepatitis, or AFLP).
3. **Positive Etiologic Serologies:** Positive **HBsAg** (requires HBV DNA, antiviral evaluation, neonatal immunoprophylaxis planning), detectable **HCV RNA**, or positive **autoimmune liver serologies** (ANA/ASMA/AMA/elevated IgG — AIH/PBC requires specialized pregnancy/postpartum flare management).
4. **Abnormal Abdominal Ultrasound:** Findings of **cirrhosis, portal hypertension/splenomegaly, biliary obstruction/choledocholithiasis, or indeterminate/suspicious focal hepatic lesion**.
5. **Pregnancy-Specific Red Flags (URGENT OB/MFM Evaluation):**
   - **Pruritus** (especially nocturnal, palms/soles) → order **fasting serum bile acids** to evaluate for **ICP**.
   - **Hypertension (BP ≥ 140/90 mmHg)**, **thrombocytopenia (< 100 K/uL)**, **RUQ/epigastric pain**, severe headache/visual changes, or hemolysis (especially >20 weeks) → urgent evaluation for **Preeclampsia / HELLP syndrome / AFLP**.
   - **Intractable nausea/vomiting with dehydration or weight loss** → manage **Hyperemesis Gravidarum**.