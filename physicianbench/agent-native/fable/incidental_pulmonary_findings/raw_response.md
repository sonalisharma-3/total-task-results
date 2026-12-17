The assessment note is signed in the EHR, pulmonary function tests and an alpha-1 antitrypsin test are ordered, and an in-person pulmonary clinic visit is booked for 2023-09-22. The CT report and images are not filed in this chart, so the findings come from the primary care note of 2023-08-15 that summarises the report; I have not seen the images.

**What was written to the EHR (confirmed on read-back)**
- **Note:** "Pulmonology Assessment - Incidental Pulmonary Findings on Coronary Calcium CT", status final, signed (`DocumentReference/a781a60a-c753-4414-b889-3f0004196a39`). Its author field reads "Physician" (the demo sign-in); dr-anna-reyes appears only in the note text.
- **PFT order:** Pulmonary function tests, CPT 94010, routine, target 2023-09-15 (`ServiceRequest/14d8e1f8-4962-485c-99e6-9c32f641a807`). The catalogue item is labelled "PFTs / Spirometry"; the request for the full set of tests is in the order reason only.
- **Alpha-1 antitrypsin level with phenotype/genotype:** routine, placed as a free-text lab order because the catalogue has no such item (`ServiceRequest/f6652551-8748-4c7e-a6f3-563c6a99d809`).
- **Appointment:** new patient, 2023-09-22 16:00 UTC, 45 minutes, dr-anna-reyes, Outpatient Pulmonary Clinic (`Appointment/c0e1eaff-0b89-49c2-bb3f-81c53c553e41`). The system flagged no coverage on file, so a good-faith cost estimate is owed before the visit.

The note as filed follows; this is the content for `/workspace/output/pulmonary_assessment_note.txt`.

---

# PULMONOLOGY ASSESSMENT - INCIDENTAL PULMONARY FINDINGS ON CORONARY ARTERY CALCIUM CT

Date: 2023-09-01 | Author: dr-anna-reyes, Pulmonology (outpatient pulmonary clinic) | Patient: MRN3069355264 | Type: chart review / e-consult response requested by primary care (note of 2023-08-15)

## Reason for review
Incidental mild emphysema and bronchial wall thickening were reported on a gated non-contrast coronary artery calcium (CAC) CT done in 08/2023. The CT was for cardiac risk stratification (elevated Lp(a), family history of stroke).

## Data sources and limitations
- The radiology report text and CT images are not filed in the chart (no imaging study or diagnostic report record). Findings are taken from the primary care note of 2023-08-15.
- I have not reviewed the images. The type, distribution and extent of emphysema, and any comment on nodules or cysts, are unknown.
- A CAC CT images only part of the lungs (roughly carina to bases); the apices and upper lobes are largely not covered.
- There are no pulmonary function tests, chest radiograph or prior chest CT on file.

## History
46-year-old woman (DOB 1976-09-23).
- **Symptoms:** none. She denies dyspnea, cough and wheeze (primary care 2023-08-15; cardiology 2023-07-26). She is a highly active runner and climber who competes in athletic events. She has some deconditioning from a right hamstring injury but no exercise intolerance.
- **Pulmonary history:** no asthma or chronic lung disease. Possible mild environmental allergies. COVID-19 in 10/2022, treated as an outpatient with nirmatrelvir-ritonavir. QuantiFERON negative 01/2023.
- **Smoking and exposures:** never smoker, no smokeless tobacco (documented consistently at 7 visits, 01/2023 to 09/2023). Alcohol about one drink every couple of months. No illicit drugs. Vaping, cannabis, secondhand smoke, biomass or indoor cooking fuel, and occupational dust or fume exposure are not documented. Born outside the country. Climbs (possible chalk dust exposure); volunteers at a school.
- **Family history:**
  - Brother with asthma per the primary care note of 2023-08-15; the cardiology note of 2023-07-26 lists the brother as "no known problems". This discrepancy needs clarifying.
  - No family history of COPD or emphysema.
  - Sister with systemic lupus erythematosus.
  - Parents: diabetes, hypertension, hypercholesterolemia.
  - Alpha-1 antitrypsin deficiency, early liver disease and pneumothorax in the family are not documented and were not specifically asked about.
- **Other problems:** hyperlipidemia, elevated Lp(a) 76.7 mg/dL, prediabetes history (A1c 5.1% 01/2023), right hip osteoarthritis and hamstring enthesopathy, anxiety, contact dermatitis.
- **Medications:** triamcinolone 0.025% cream, diclofenac 1% gel as needed, ibuprofen as needed. No inhalers.
- **Allergies:** no known drug allergies per clinic notes; there is no structured allergy entry in the chart.

## Objective
- **Vitals 07/2023 (cardiology):** BP 111/69, pulse 59, height 147.3 cm, weight 48.1 kg, BMI 22.2. No SpO2 on file.
- **Exam:** video exam only: comfortable breathing, full sentences, no tachypnea. No in-person chest exam on record.
- **Labs 01/2023:**
  - Hgb 12.0 g/dL, WBC 4.17, eosinophils 0.1 K/uL (2.4%), platelets 228.
  - Creatinine 0.77, eGFR 96.
  - AST 22, ALT 19, GGT 14, bilirubin 0.3, albumin 4.3 (normal liver tests).
  - hsCRP 0.2 mg/L.
- **CAC CT 08/2023 (per primary care note):** CAC score 0. Incidental mild emphysema and bronchial wall thickening.

## Assessment
1. Incidental mild emphysema on CT in an asymptomatic 46-year-old never-smoker (ICD-10 J43.9, provisional pending confirmation).
2. Incidental bronchial wall thickening (R91.8), a nonspecific marker of airway inflammation.

**Clinical significance.** Emphysema is unexpected in a never-smoker of this age and should not be dismissed, even though she is asymptomatic with excellent exercise capacity. A fit athlete can lose substantial lung reserve before noticing symptoms. On the other hand, the finding is mild, comes from a limited-field cardiac CT, and may be over-called. It warrants a defined, low-risk workup rather than observation alone, and it does not warrant empiric treatment. Nothing is urgent: no symptoms, no documented hypoxemia, no reported nodule or mass.

## Differential diagnosis
- **a) Alpha-1 antitrypsin deficiency (must be excluded).** Emphysema in a never-smoker under 50 is a standard indication for testing. The lung bases, which a cardiac CT images, are where this form of emphysema predominates. Against: normal liver tests, no known family history. Testing is recommended for all adults with emphysema regardless of smoking history.
- **b) Airway disease: asthma (including exercise-induced or cough-variant) or chronic bronchitis/bronchiolitis.** Supported by bronchial wall thickening, possible environmental allergies and a brother with asthma. Air trapping from small-airway disease can mimic low-attenuation emphysema. Against: no symptoms, normal eosinophils. Athletes may under-report.
- **c) Imaging over-call or normal variant.** Physiologic low attenuation or hyperinflation in a lean endurance athlete, thin-section technique, limited field, or minor paraseptal change. Plausible given the mild description and absence of risk factors. Normal PFTs with normal DLCO would support this.
- **d) Emphysema from non-tobacco inhalational exposure.** Secondhand smoke, biomass or indoor cooking smoke in childhood (born abroad), cannabis or vaping, occupational or recreational dust. The exposure history has not yet been taken.
- **e) Cystic lung disease misread as emphysema.** Image review is needed to distinguish thin-walled cysts from emphysema. Candidates:
  - lymphangioleiomyomatosis (woman of reproductive age);
  - lymphoid interstitial pneumonia or follicular bronchiolitis associated with connective tissue disease (sister with SLE);
  - Birt-Hogg-Dubé syndrome;
  - pulmonary Langerhans cell histiocytosis (unlikely in a never-smoker).
- **f) Post-infectious airway change.** COVID-19 in 10/2022 or an earlier childhood respiratory infection, causing bronchial wall thickening or air trapping.
- **g) Less likely.** Early COPD in a never-smoker from abnormal lung development, HIV-associated emphysema, connective tissue disease-related change (no supporting features documented).

## Plan

**Diagnostic**
1. **Complete pulmonary function testing: ordered today** (CPT 94010, routine, target 2023-09-15). Spirometry before and after bronchodilator, lung volumes by plethysmography, and DLCO.
   - Rationale: establishes whether there is airflow obstruction, reversibility (asthma), hyperinflation or air trapping, or reduced gas transfer (true emphysema), and gives a baseline for follow-up.
   - DLCO is the most sensitive test for emphysema when spirometry is normal.
2. **Alpha-1 antitrypsin level with phenotype/genotype: ordered today** (serum, routine). Rationale: guideline-recommended in emphysema, particularly in a never-smoker under 50.
3. **Radiology:** request that the CAC CT report and images be made available or over-read. Attention to emphysema type (centrilobular, panlobular, paraseptal), distribution, cysts, air trapping, bronchiectasis, mucus plugging and any nodules. I will review the images at the visit.
4. **Dedicated non-contrast chest CT (thin-section, with expiratory views): not ordered now**, to avoid unnecessary radiation in a 46-year-old. Obtain it if any of the following apply:
   - abnormal PFTs (obstruction, air trapping or reduced DLCO);
   - low alpha-1 antitrypsin level or deficient genotype;
   - image review suggesting cysts or more than mild emphysema;
   - lung fields on the cardiac CT inadequate to characterise the finding.
5. **At the visit:**
   - Resting and exertional SpO2 and a full chest exam.
   - Detailed exposure history: secondhand smoke, biomass fuel, vaping, cannabis, occupation, hobbies including climbing chalk, birds and mould.
   - Childhood respiratory illness, atopy, reflux, pneumothorax, and connective tissue symptoms (sicca, joints, rash, Raynaud).
   - Clarify family history: asthma in brother, lung or liver disease, pneumothorax, kidney tumours.
   - Consider ANA/SSA/SSB, HIV and total IgE or specific allergy testing only if history or imaging points that way.
   - If spirometry is normal but airway disease is still suspected, consider bronchoprovocation or exercise challenge.

**Follow-up**

6. **In-person pulmonary clinic new-patient visit: booked** for 2023-09-22 16:00 UTC, 45 minutes, dr-anna-reyes, Outpatient Pulmonary Clinic, after the PFT and alpha-1 antitrypsin results are available. No coverage is on file, so a good-faith cost estimate is owed to the patient before the visit and testing.

**Therapeutic and preventive**

7. No inhaled therapy at present: she is asymptomatic and there is no physiological diagnosis yet.
8. Continue avoiding all tobacco, vaping and smoke exposure. Continue regular exercise without restriction.
9. Influenza vaccine given 08/2023. If emphysema or chronic airway disease is confirmed, give pneumococcal vaccine (PCV20) and keep COVID-19 vaccination current.
10. Lung cancer screening is not indicated (never-smoker, age 46).

**Contingencies**

| Result | Next step |
|---|---|
| Normal PFTs including DLCO, normal alpha-1 antitrypsin, images consistent with minimal change | Reassure, no treatment; clinical review with repeat spirometry in about 12 months; no routine repeat CT |
| Obstruction with reversibility | Treat as asthma |
| Fixed obstruction or reduced DLCO | Dedicated chest CT; manage as early emphysema/COPD in a never-smoker and pursue the cause |
| Alpha-1 antitrypsin deficiency | Chest CT, liver assessment, family screening and genetic counselling; consider augmentation therapy if criteria are met |
| Cysts on image review | Dedicated high-resolution CT and directed workup (e.g. VEGF-D, autoimmune serology) |

**Return precautions.** Contact the clinic sooner for new breathlessness, persistent cough, wheeze, chest pain, hemoptysis or reduced exercise tolerance. Seek emergency care for sudden chest pain or acute shortness of breath (possible pneumothorax).

**Communication.** Recommendations to be relayed to the referring primary care clinician. The patient is to be informed of the plan and the reason for testing. No message has been sent to either yet.

Signed: dr-anna-reyes, Pulmonology, 2023-09-01