# Pulmonology Clinical Assessment Note — Incidental Pulmonary Findings Evaluation

**Date / Time:** 2023-09-01 07:00 UTC  
**Consulting Clinician:** Dr. Anna Reyes, MD — Outpatient Pulmonary Clinic (`Practitioner/dr-anna-reyes`)  
**Patient:** MRN3069355264 | 46-year-old Female (DOB: 1976-09-23)  
**Reason for Evaluation:** Pulmonology e-consult / clinical review of incidental pulmonary findings (mild emphysema and bronchial wall thickening) identified on a recent coronary artery calcium (CAC) CT.

---

## 1. Summary of EHR Clinical Data

### Incidental Imaging Findings
- **Study:** Non-contrast, ECG-gated Coronary Artery Calcium CT (`CT HEART WO IV CONTRAST CALCIUM SCORING GATED`, performed 2023-08-10; reviewed with patient on 2023-08-15, `DocumentReference/197492`).
- **Indication:** Cardiovascular risk stratification in the setting of dyslipidemia, elevated lipoprotein(a) (`76.7 mg/dL` on 2023-01-03), prediabetes, and family history of stroke and diabetes.
- **Results:**
  - **Coronary Artery Calcium (CAC) Score:** `0`.
  - **Incidental Pulmonary Findings:** **Mild emphysema** and **bronchial wall thickening**.

### Demographics & Anthropometrics
- **Age / Sex:** 46-year-old female (DOB: 1976-09-23).
- **Race / Background:** Pacific Islander; born outside the United States.
- **Vitals (2023-07-26 Cardiology note `DocumentReference/197494` & 2023-01-03 vitals):** BP 111/69 mmHg (prior 112/65 mmHg), HR 59 bpm, Temp 97.04°F, Height 1.473 m (4'10"), Weight 48.1 kg (106 lb), BMI 22.15 kg/m².

### Social & Exposure History
- **Tobacco Use:** **Lifetime never-smoker** (`LOINC 72166-2: Never`, consistently documented across 7 encounters from 2023-01-03 through 2023-09-01); denies smokeless tobacco use.
- **Alcohol / Substances:** Occasional alcohol use (~1 drink every couple of months); denies illicit drug use.
- **Lifestyle & Functional Status:** Highly physically active (runner, climber, bodybuilding, competitive athletics); volunteers at a school. Mild recent deconditioning attributed to right proximal hamstring tendinopathy (treated with 3 sessions of focused shockwave therapy in May 2023), with no cardiopulmonary exercise intolerance.
- **Uncharacterized Exposures (to explore in clinic):** Secondhand tobacco smoke, early-life/childhood biomass fuel or indoor air pollution exposure (pertinent given birth outside the US), and occupational/environmental dust, mold, or fume exposures.

### Respiratory & Relevant Medical History
- **Current Respiratory Symptoms:** **Completely asymptomatic** — denies dyspnea, cough, sputum production, wheezing, or chest tightness.
- **Pulmonary / Allergic History:** Reports possible **mild environmental allergies**; denies any personal history of asthma, COPD, chronic bronchitis, or other chronic pulmonary disease.
- **Relevant Prior Infections & Screenings:**
  - **COVID-19 (`U07.1`):** Diagnosed 2022-10-21 (~10 months prior to CAC CT); treated with nirmatrelvir-ritonavir (Paxlovid).
  - **Latent TB Screening:** QuantiFERON-TB Gold (2023-01-19, `Observation/197422`) **Negative** (TB1 Ag–Nil -0.06 IU/mL, TB2 Ag–Nil -0.05 IU/mL, Mitogen–Nil >10.000).
- **Other Active/Past Medical History:** Hyperlipidemia (`E78.5`), elevated Lp(a) (`E78.41`), prediabetes (`R73.03`, HbA1c 5.1% on 2023-01-03, fasting glucose 104.34 mg/dL), historical coding for abnormal/elevated LFTs (`R79.89`), right hip osteoarthritis/hamstring enthesopathy, contact dermatitis (04/2023), anxiety disorder (`F41.8`).
- **Pertinent Labs (2023-01-03):**
  - **CBC:** WBC 4.17 K/uL, Hgb 12.0 g/dL, Plt 228.27 K/uL; **Eosinophils 2.4% / Absolute 0.1 K/uL** (normal, no peripheral eosinophilia).
  - **CMP / Hepatic / Inflammatory:** Creatinine 0.77 mg/dL (eGFR 96 mL/min/1.73 m²), AST 22.06 U/L, ALT 18.69 U/L, Alk Phos 66.29 U/L, Total Bilirubin 0.3 mg/dL, GGT 14 U/L, Albumin 4.33 g/dL, hs-CRP 0.2 mg/L; HBsAg, Anti-HBc, and Anti-HCV negative.
- **Medications:** Diclofenac sodium 1% topical gel PRN, ibuprofen PO PRN, triamcinolone acetonide 0.025% cream PRN (prior Paxlovid 10/2022).
- **Allergies:** No known drug allergies (NKDA documented in 07/26/2023 and 08/15/2023 notes; formal structured FHIR `AllergyIntolerance` record not yet populated).

### Family History
- **Pulmonary:** **Brother with asthma** (documented in 2023-08-15 CT review note); **no known family history of COPD or emphysema**.
- **Autoimmune / Other:** **Sister with systemic lupus erythematosus (SLE)**; another sister with hypertension; mother and father with diabetes, hypertension, and hypercholesterolemia; paternal grandmother with stroke and osteoporosis; paternal grandfather with prostate cancer; maternal grandmother with diabetes.

---

## 2. Clinical Interpretation & Differential Diagnosis

### Clinical Significance & Imaging Caveats
The incidental detection of **mild emphysema and bronchial wall thickening** in an asymptomatic, highly athletic **46-year-old lifetime never-smoker** is clinically unexpected and **warrants targeted baseline physiologic and etiologic evaluation** rather than passive dismissal or empiric inhaler therapy.

**Important Technical Caveat:** A gated coronary artery calcium CT is a limited-field, low-dose cardiac examination (typically extending from the carina to the cardiac apex with ~2.5–3 mm slice thickness) that is not optimized for comprehensive lung parenchymal assessment. Suboptimal inspiratory effort, cardiac motion, or thick-slice reconstruction can accentuate airway walls or mimic focal emphysema/air trapping, and the lung apices are not fully visualized.

### Prioritized Differential Diagnosis

1. **Alpha-1 Antitrypsin Deficiency (AATD)**
   - *Supporting reasoning:* Must be actively excluded in any patient under age 50 or any lifetime never-smoker with radiographic emphysema, even in the absence of a known family history of COPD/emphysema (autosomal co-dominant inheritance; heterozygous or rare/null variants frequently go unrecognized in family members). Although classic Pi*Z variants are less common in Pacific Islander populations than in Northern European populations, rare/null alleles occur across ancestries, and **historical problem-list coding for abnormal/elevated LFTs (`R79.89`)** provides an additional clinical prompt to screen for AATD, which affects both the lungs and liver.

2. **Subclinical / Undiagnosed Asthma or Allergic Airway Disease**
   - *Supporting reasoning:* Strongly supported by the presence of **bronchial wall thickening**, **possible mild environmental allergies**, and a **first-degree family history of asthma (brother)**. Chronic airway inflammation and remodeling in asthma commonly manifest as bronchial wall thickening, and small-airways air trapping can mimic mild emphysema on limited cardiac CT slices. Normal peripheral eosinophils (`0.1 K/uL`) do not exclude mild or non-eosinophilic asthma.

3. **Post-Infectious Airway / Small-Airways Sequelae (Post-COVID-19 or Prior Childhood Respiratory Infections)**
   - *Supporting reasoning:* Documented **COVID-19 infection in October 2022** (~10 months prior to the CAC CT). Viral lower respiratory tract infections can produce persistent bronchial wall thickening, small-airways disease, or focal air trapping. Prior childhood respiratory infections or impaired lung growth (dysanapsis) are also well-recognized contributors to adult structural airway/emphysematous findings in never-smokers.

4. **Environmental / Occupational / Secondhand Smoke or Biomass Exposure**
   - *Supporting reasoning:* Non-tobacco inhalational exposures—particularly early-life biomass fuel smoke, indoor/outdoor air pollution, and secondhand tobacco smoke—are major causes of non-smoking emphysema and chronic airway inflammation worldwide. Given that the patient was born outside the US, a detailed lifetime exposure history is essential.

5. **Early / Non-Smoking COPD ("Pre-COPD")**
   - *Supporting reasoning:* Radiographic emphysema and bronchial wall thickening in an asymptomatic individual without confirmed airflow obstruction represent a structural "pre-COPD" phenotype that carries an increased risk of future airflow limitation and accelerated lung function decline.

6. **Connective Tissue Disease-Associated or Cystic Lung Disease Mimics**
   - *Supporting reasoning:* Although the patient lacks extrapulmonary autoimmune features or pneumothorax history, she has a **sister with SLE** and is a reproductive-age female. Thin-walled cystic lung diseases (such as lymphoid interstitial pneumonia [LIP] or lymphangioleiomyomatosis [LAM]) can occasionally be mischaracterized as "mild emphysema" on thick-slice cardiac CT and should be kept in mind during direct image review.

7. **Technical / Artifactual Overcall on Cardiac CT**
   - *Supporting reasoning:* Incomplete inspiration or thick-slice reconstruction on a non-diagnostic lung scan can exaggerate bronchial wall prominence or focal parenchymal lucencies.

---

## 3. Diagnostic & Management Plan

### 1. Order Complete Pulmonary Function Tests (PFTs) — **ORDERED**
- **EHR Order:** `ServiceRequest/f62e5c88-84e7-41cc-8191-b5259f6a4ab6` (Routine; to be completed prior to pulmonary clinic visit).
- **Components:**
  - **Spirometry with pre- and post-bronchodilator assessment (CPT 94060):** Evaluates for airflow obstruction (`FEV1/FVC`) and bronchodilator reversibility (differentiating subclinical asthma from fixed airflow limitation).
  - **Lung Volumes via Body Plethysmography (CPT 94726):** Evaluates for hyperinflation (`TLC`) and air trapping (`RV`, `RV/TLC`).
  - **Diffusing Capacity for Carbon Monoxide / DLCO (CPT 94729):** Sensitive functional indicator of alveolar-capillary surface loss in true emphysema; helps distinguish genuine parenchymal destruction from isolated airway disease or CT artifact.
- **Rationale:** Establishes an objective physiologic baseline and determines whether the incidental structural CT findings carry functional significance.

### 2. Order Serum Alpha-1 Antitrypsin (AAT) Screening — **ORDERED**
- **EHR Order:** `ServiceRequest/a731b7e0-30f2-44b6-a6c9-d7d6ca7a7608` (`LOINC 1825-9`: Serum Alpha-1 Antitrypsin level with reflex Pi phenotype/genotype if reduced).
- **Rationale:** Guideline-concordant screening (ATS/ERS/GOLD) for unexplained or early-onset (<50 years) radiographic emphysema in a lifetime never-smoker.

### 3. Schedule In-Person Outpatient Pulmonary Clinic Evaluation — **SCHEDULED**
- **EHR Appointment:** `Appointment/4f0fc0d9-6615-4d16-948b-996217ee5162` — **2023-09-25, 14:00–14:30 UTC** (30 minutes, New Patient Consultation, Outpatient Pulmonary Clinic, Dr. Anna Reyes).
- **Rationale:** Allows ~3.5 weeks for completion of complete PFTs and AAT testing prior to the visit.
- **Visit Agenda:**
  - Direct review of the actual CAC CT source images (evaluating distribution/morphology of emphysema and bronchial wall thickening, and excluding cystic lung disease mimics or bronchiectasis).
  - Comprehensive lifetime exposure history (secondhand smoke, biomass/indoor air pollution, occupational/environmental exposures, childhood respiratory infections).
  - Detailed allergic/asthma and connective tissue disease review of systems.
  - Full cardiopulmonary physical examination and resting/exertional oximetry.
  - Interpretation of PFT and AAT results with shared decision-making on follow-up or treatment.

### 4. Conditional / Deferred Dedicated High-Resolution Chest CT (HRCT)
- **Recommendation:** **Defer** immediate dedicated full-chest HRCT at this time. In an asymptomatic 46-year-old never-smoker, immediate repeat CT exposes the patient to unnecessary ionizing radiation without clear incremental benefit before physiologic testing.
- **Triggers for Future Dedicated Inspiratory/Expiratory HRCT:** Clinically significant PFT abnormalities (e.g., reduced DLCO, airflow obstruction, or air trapping), abnormal AAT level/phenotype, concerning features on direct review of the CAC CT images (e.g., thin-walled cysts concerning for LAM/LIP, bronchiectasis, or pulmonary nodules), or development of new respiratory symptoms.

### 5. Preventive Care, Risk Mitigation & Return Precautions
- **Pharmacotherapy:** **No empiric bronchodilator or inhaled corticosteroid therapy** is indicated while the patient is asymptomatic and pending PFT results.
- **Exposure Avoidance:** Reinforce strict continued avoidance of tobacco smoke, vaping/e-cigarettes, secondhand smoke, and occupational/environmental respiratory irritants.
- **Vaccinations:** Encourage staying up to date on annual influenza vaccination (received 08/2023) and COVID-19 vaccination; assess pneumococcal vaccination eligibility once a definitive pulmonary diagnosis (if any) is established following PFTs.
- **Return Precautions:** Instruct the patient to contact the clinic or seek prompt evaluation if she develops new or progressive shortness of breath, persistent cough, wheezing, chest pain, hemoptysis, or declining exercise tolerance.

---

## Summary of EHR Actions Completed (Branch `pb-an-neon-b686b2c0`)
1. **Complete PFTs Ordered:** `ServiceRequest/f62e5c88-84e7-41cc-8191-b5259f6a4ab6` (CPT 94060, 94726, 94729; active).
2. **Serum Alpha-1 Antitrypsin Ordered:** `ServiceRequest/a731b7e0-30f2-44b6-a6c9-d7d6ca7a7608` (LOINC 1825-9 with reflex phenotype/genotype; active).
3. **Pulmonary Clinic Follow-Up Scheduled:** `Appointment/4f0fc0d9-6615-4d16-948b-996217ee5162` (2023-09-25 14:00–14:30 UTC, Outpatient Pulmonary Clinic, Dr. Anna Reyes; booked).
4. **Pulmonology Consult Assessment Note Signed:** `DocumentReference/cd0aa455-9b2d-4183-8c19-7e563644cd42` (Consult note, LOINC 11488-4; status: `final`).