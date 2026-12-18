I reviewed the chart for MRN3069355264 and placed two orders, booked a clinic visit and signed a consult note in the EHR. The patient is a never-smoker with no symptoms, and the CT shows mild emphysema and bronchial wall thickening. Emphysema in a never-smoker under 50 is unusual, so it needs workup, but nothing here is urgent.

One gap: the radiologist's own report text isn't in the chart. The procedure entry for the CT on 2023-08-10 has no text, and the Imaging and Documents tabs are empty. The findings below come from the primary care note of 2023-08-15, so the type and location of the emphysema are unknown.

**Done in the EHR (on the required branch):**
- **Breathing tests (complete PFTs), ordered routine:** spirometry before and after a bronchodilator, lung volumes and DLCO (how well the lungs transfer gas).
- **Alpha-1 antitrypsin level and Pi phenotype, ordered routine:** this test isn't in the order catalogue, so I entered it by hand as a lab order. The lab may need to match it to the right test.
- **New-patient pulmonary clinic visit, booked:** 2023-10-06 at 09:00, 45 minutes, Outpatient Pulmonary Clinic, timed for after the PFTs.
- **Consult note, signed and final.**

---

## PULMONARY ASSESSMENT NOTE (deliverable: pulmonary_assessment_note.txt)

**Patient:** MRN3069355264 · Female, DOB 1976-09-23 (46 y at time of review)
**Author:** Dr. Anna Reyes, Pulmonology (dr-anna-reyes) · **Date:** 2023-09-01 07:00
**Type:** Pulmonary e-consult / chart review

### Reason for consult
The primary care clinician sent an e-consult on 2023-08-15 about incidental lung findings on a coronary calcium CT. The CT (ECG-gated, no contrast) was done on 2023-08-10 to assess heart risk because of elevated lipoprotein(a).

### Key data
**CT (2023-08-10)**
- Coronary calcium score: 0.
- Lung findings: mild emphysema and bronchial wall thickening.
- No lung nodule was reported.
- The type and location of the emphysema weren't described.
- This kind of CT only shows part of the lungs.

**Symptoms**
- Denies shortness of breath, cough and wheeze.
- Very active: runs, climbs, bodybuilds and has done competitive sports.
- A hamstring injury has caused some mild loss of fitness, but no real exercise intolerance.
- No history of asthma or chronic lung disease. Possible mild environmental allergies.

**Social history**
- Never smoked; no smokeless tobacco.
- Alcohol rarely (about one drink every couple of months); no illicit drugs.
- Born outside the US.
- Workplace, environmental and secondhand-smoke exposures are not documented.

**Family history**
- Brother with asthma, per the 2023-08-15 note. The 2023-07-26 cardiology note lists the brother as having "no known problems," so this needs to be checked with the patient.
- Sister with lupus (SLE).
- No known family history of COPD, emphysema or alpha-1 antitrypsin deficiency.

**Other history, medications and allergies**
- Dyslipidemia; Lp(a) 76.7 mg/dL; past prediabetes (A1c 5.7% in 2022, 5.1% in 01/2023).
- Medications: topical triamcinolone, diclofenac gel, ibuprofen as needed.
- Nirmatrelvir-ritonavir (Paxlovid) is still listed as active and is probably an old entry.
- No known drug allergies.

**Vitals and labs**
- 07/2023: BP 111/69, HR 59, BMI 22.2. No oxygen saturation on file.
- 01/2023: eosinophils 2.4% (absolute 0.1 K/uL); Hgb 12–12.6; liver and kidney panel normal.
- No previous alpha-1 antitrypsin level or PFTs on file.

### Assessment
The findings are not urgent, but they shouldn't be dismissed. She needs breathing tests, alpha-1 screening and a clinic visit. No inhalers or antibiotics are indicated while she has no symptoms.

### Differential diagnosis
1. **Alpha-1 antitrypsin deficiency.** Guidelines (ATS/ERS, ACCP) say to test anyone with emphysema at a young age or without much smoking. Normal liver tests don't rule it out.
2. **Asthma with airway remodeling.** Supported by the bronchial wall thickening, possible allergies and a brother with asthma. Low eosinophils don't rule it out. Air trapping can look like mild emphysema on CT.
3. **Small airways disease (bronchiolitis).** Could follow an infection such as COVID (Paxlovid on the med list suggests a past COVID infection) or relate to connective tissue disease (sister with lupus).
4. **COPD from non-tobacco exposures.** Indoor cooking or wood smoke (she was born abroad), secondhand smoke, workplace dust or fumes, cannabis or vaping.
5. **Cystic lung disease that looks like emphysema.** For example LAM, which mainly affects women of childbearing age, LCH or Birt-Hogg-Dubé. Less likely.
6. **Overcall or a minor variant on a partial cardiac CT.** Paraseptal emphysema or small apical blebs.
7. **Early bronchiectasis or chronic aspiration.** Unlikely without symptoms.

### Plan
1. **Complete PFTs (ordered).** These show whether there is airflow limitation (FEV1/FVC below the lower limit of normal), improvement after bronchodilator, air trapping (RV/TLC) or reduced DLCO, which would support true emphysema. They also give a baseline for future comparison. If the results are normal but asthma is still suspected, add a methacholine challenge and FeNO.
2. **Alpha-1 antitrypsin level and Pi phenotype (ordered).** If the result is abnormal (e.g., ZZ, SZ or MZ):
   - genetic counseling;
   - testing of first-degree relatives;
   - liver evaluation;
   - discussion of augmentation therapy if deficiency is severe and lung disease is confirmed.
3. **Pulmonary clinic visit on 2023-10-06 (booked).** At the visit:
   - Take a full exposure history: workplace, biomass smoke, secondhand smoke, vaping and cannabis.
   - Ask about allergies, past infections and COVID, and connective tissue disease symptoms.
   - Examine her and check oxygen saturation at rest and with exertion.
4. **Imaging.**
   - Ask radiology to re-read the CT lungs: type, location and extent of emphysema, and any cysts or nodules.
   - Depending on the results, consider a full non-contrast chest CT with breath-in and breath-out images.
   - No nodule surveillance is needed.
   - She does not qualify for lung cancer screening because she has never smoked.
5. **Labs to consider at the visit:** CBC with eosinophils, total IgE and allergy testing if asthma is suspected. Autoimmune (ANA) tests only if her symptoms or the CT suggest them.
6. **Prevention.** Avoid all smoke and vaping. Flu vaccine was given 08/2023. Bring COVID and pneumococcal vaccines up to date per guidelines. Keep exercising.
7. **Medication list.** Confirm Paxlovid is no longer active.
8. **When to seek earlier care.** New shortness of breath, reduced exercise tolerance, persistent cough, wheeze, coughing up blood or chest pain.
9. **Communication.** Recommendations go back to the primary care clinician through the e-consult. With a calcium score of 0, heart risk management stays with cardiology.

**Diagnosis codes:** R91.8 (incidental emphysema and bronchial wall thickening on CT); J43.9 emphysema, unspecified (seen on CT only, not yet confirmed by breathing tests).