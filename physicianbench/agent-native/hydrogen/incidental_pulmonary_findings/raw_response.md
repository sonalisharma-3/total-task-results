# Outpatient Pulmonary Consultation & Clinical Assessment Note

**Date/Time:** 2023-09-01 07:00 UTC  
**Consulting Pulmonologist:** Dr. Anna Reyes, MD (`Practitioner/dr-anna-reyes`), Outpatient Pulmonary Clinic  
**Patient:** `MRN3069355264` | **DOB:** 1976-09-23 (46-year-old Female)  
**EHR Branch:** `pb-an-hydrogen-5a6883ae`

---

## 1. Reason for Consultation
Pulmonary evaluation and follow-up recommendations for incidental pulmonary findings (**mild emphysema** and **bronchial wall thickening**) identified on a recent coronary artery calcium (CAC) scoring CT performed for cardiovascular risk stratification.

---

## 2. Summary of Clinical Data Retrieved from the EHR

### CT Imaging Findings
- **Procedure:** `CT HEART WO IV CONTRAST CALCIUM SCORING GATED` (CPT `IMGCT0024`), performed `2023-08-10` (ordered `2023-07-26` for CAD risk stratification in the setting of elevated lipoprotein(a) `76.7 mg/dL` and family history of stroke).
- **Findings** (summarized in `DocumentReference/197492`, Progress Note dated `2023-08-15`; no separate radiology `DiagnosticReport` is filed in the EHR):
  - **Coronary Artery Calcium (CAC) Score:** 0.
  - **Incidental Pulmonary Findings:** **Mild emphysema** and **bronchial wall thickening**.

### Demographics, Vitals & Social History
- **Demographics:** 46-year-old female (DOB `1976-09-23`), Pacific Islander.
- **Vitals (`2023-07-26` Cardiology note):** BP 111/69 mmHg, HR 59 bpm, Height 1.473 m (4'10"), Weight 48.1 kg (106 lb), BMI 22.15 kg/m².
- **Tobacco/Smoking Status:** **Lifelong never-smoker** (consistently documented across 7 `social-history` Observations from `2023-01-03` to `2023-09-01`, LOINC `72166-2`, and in clinical notes; no smokeless tobacco).
- **Substance Use:** Minimal alcohol (~1 drink every couple of months); denies illicit drug use.
- **Functional Status & Lifestyle:** Very physically active—runs, climbs, bodybuilding, participates in competitive athletic events. Currently experiencing mild deconditioning related to a right hamstring tendinopathy/injury (treated with 3 sessions of focused shockwave therapy in May 2023), with **no significant exercise intolerance**.
- **Environmental/Background:** Born outside the US; volunteers at a school.

### Respiratory History & Symptoms
- **Symptoms:** **Completely asymptomatic** from a respiratory standpoint. Denies shortness of breath/dyspnea, cough, sputum production, or wheezing (documented in both `2023-07-26` and `2023-08-15` notes).
- **Past Pulmonary History:** Denies asthma or any other chronic pulmonary disorder. Reports possible mild environmental allergies.
- **TB Screening:** QuantiFERON-TB Gold (`2023-01-19`) was **Negative**.
- **Medications:** Diclofenac sodium 1% topical gel PRN, ibuprofen PO PRN, triamcinolone acetonide 0.025% cream. No inhaled or respiratory medications.
- **Allergies:** Progress notes document "No known drug allergies" (structured `AllergyIntolerance` is not populated in FHIR).

### Family History
- **Respiratory:** Brother with **asthma** (documented in `2023-08-15` Progress Note; note `2023-07-26` Cardiology note listed brother as having no known problems). **No family history of COPD or emphysema.**
- **Other:** Sister with systemic lupus erythematosus (SLE); another sister with hypertension; mother and father with diabetes, hypertension, and hypercholesterolemia; paternal grandmother with stroke and osteoporosis; paternal grandfather with prostate cancer; maternal grandmother with diabetes.

### Pertinent Laboratory Data (`2023-01-03` & `2023-01-19`)
- **CBC:** WBC 4.17 K/uL, Hgb 12.0 g/dL, Hct 39.6%, Plt 228.27 K/uL, Eosinophils 2.4% (0.1 K/uL).
- **CMP:** Cr 0.77 mg/dL (eGFR 96 mL/min/1.73 m²), AST 22.06 U/L, ALT 18.69 U/L, Alk Phos 66.29 U/L, Total Bilirubin 0.3 mg/dL, Albumin 4.33 g/dL.
- **Lipid/Metabolic:** Lp(a) 76.7 mg/dL, HbA1c 5.1%, hs-CRP 0.2 mg/L.

---

## 3. Clinical Assessment & Interpretation

This is a **46-year-old lifelong never-smoker** who is **asymptomatic and highly athletic**, found incidentally to have **mild emphysema** and **bronchial wall thickening** on a gated, non-contrast cardiac CT (CAC score 0).

- **Clinical Significance:** The finding of emphysema in a never-smoker under age 50 is unexpected and discordant with her normal exercise tolerance and complete absence of respiratory symptoms. Importantly, a coronary artery calcium CT is a **gated, non-contrast, limited-field-of-view** study reconstructed for cardiac calcium scoring rather than dedicated lung parenchymal evaluation; technical factors (e.g., slice thickness, cardiac kernel, non-maximal inspiration, or beam-hardening) can occasionally produce overcall of mild emphysema or bronchial wall thickening. Nevertheless, **true early/subclinical parenchymal or airway disease cannot be assumed to be artifact without objective physiologic and targeted laboratory evaluation**, particularly given the need to exclude genetic or exposure-related etiologies in a young never-smoker.
- **Workup vs. Monitoring Determination:** **Targeted non-invasive workup is warranted** (rather than immediate reassurance/monitoring alone or immediate invasive/high-radiation testing) to establish baseline pulmonary physiology and exclude treatable or heritable conditions before deciding on long-term surveillance.

---

## 4. Differential Diagnosis

1. **Alpha-1 Antitrypsin Deficiency (AATD):**
   - *Supporting reasoning:* Classic genetic cause of premature emphysema in young (<50 years) never-smokers. Because AATD is inherited in an autosomal codominant manner and is frequently underdiagnosed, the absence of a known family history of COPD/emphysema does **not** rule it out.
2. **Asthma / Subclinical Airway Inflammation:**
   - *Supporting reasoning:* Bronchial wall thickening is a nonspecific sign of airway inflammation or remodeling. The patient has possible mild environmental allergies and a brother with asthma, though she currently denies wheezing, cough, or dyspnea.
3. **Prior Environmental, Biomass, or Secondhand Smoke Exposure / Post-Infectious Changes:**
   - *Supporting reasoning:* The patient was born outside the US; prior childhood lower respiratory tract infections, secondhand smoke exposure, or indoor biomass/air pollution exposure can lead to mild structural emphysema and bronchial wall thickening in lifelong never-smokers.
4. **CT Technical Artifact / Incidental Overcall on Cardiac-Gated CT:**
   - *Supporting reasoning:* Limited field-of-view, cardiac-gated acquisition, and non-dedicated lung reconstruction kernels can mimic mild emphysema or bronchial wall thickening—particularly plausible given her complete lack of symptoms and high athletic capacity (running, climbing, bodybuilding).
5. **Connective Tissue / Autoimmune-Associated Airway or Parenchymal Disease:**
   - *Supporting reasoning:* Family history of SLE in a sister; autoimmune conditions can occasionally manifest with small-airways disease or cystic/emphysematous changes, though she has no systemic autoimmune symptoms.

---

## 5. Diagnostic & Management Plan

### Actions Executed in the EHR
1. **Pulmonary Function Testing Ordered (`ServiceRequest/a53c6826-d2fe-4155-8fbf-a5843c3462ce`):**
   - **Order:** Complete Pulmonary Function Tests — **Spirometry (pre- and post-bronchodilator), Lung Volumes (plethysmography), and Diffusing Capacity for Carbon Monoxide (DLCO)** (CPT `94060`, routine).
   - **Rationale:** Objectively assess for airflow obstruction, bronchodilator responsiveness (to evaluate for underlying asthma/airway hyperreactivity), air trapping/hyperinflation, and gas-exchange impairment (DLCO is particularly sensitive for early emphysema).
2. **Alpha-1 Antitrypsin Testing Ordered (`ServiceRequest/1a536ff6-ef25-4cdc-af89-f3592e9310ef`):**
   - **Order:** **Alpha-1 Antitrypsin (AAT) Serum Level and Phenotype/Genotype** (CPT `82103`, routine).
   - **Rationale:** Mandatory evaluation to rule out AATD in any never-smoker under age 50 with emphysema on CT.
3. **Outpatient Pulmonary Clinic Follow-Up Scheduled (`Appointment/4c799059-f2f7-4063-8b3c-c429ca82f13c`):**
   - **Appointment:** In-person Office Visit with **Dr. Anna Reyes** at **Outpatient Pulmonary Clinic** on **2023-09-15 at 10:00 UTC** (30 minutes), timed to follow completion of PFTs and AAT testing.
4. **Clinical Assessment Note Documented & Signed (`DocumentReference/93e6914c-ba92-4494-87f1-ef61805b9468`):**
   - **Note:** `Pulmonary Consultation - Incidental CT Findings Evaluation` (LOINC `11488-4`, `Consult note`), signed as `final`.

### Additional Clinical Management & Follow-Up Recommendations
- **Direct Imaging Review:** Review the `2023-08-10` CAC CT DICOM images directly with radiology/pulmonology to characterize the distribution and severity of emphysema and bronchial wall thickening. Defer a dedicated diagnostic full-chest CT/HRCT until PFTs, AAT results, and direct image review are completed, avoiding unnecessary radiation if findings are minimal or artifactual.
- **In-Person Clinical Evaluation (`2023-09-15`):** Perform a comprehensive cardiopulmonary physical exam, obtain a detailed exposure history (secondhand smoke, biomass/indoor air pollution, occupational exposures, childhood respiratory infections), and review PFTs, AAT level/phenotype, and CT images with the patient.
- **Pharmacotherapy:** **No empiric inhaler therapy** is indicated at this time given complete absence of respiratory symptoms and preserved exercise tolerance.
- **Preventive Counseling & Return Precautions:** Counsel on strict avoidance of tobacco smoke, vaping, and inhaled irritants; maintain routine immunizations (influenza, COVID-19, pneumococcal as indicated). Instruct patient to seek prompt evaluation if she develops dyspnea, persistent cough, wheezing, chest tightness, or unexplained decline in exercise tolerance.