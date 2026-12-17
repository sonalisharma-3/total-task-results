I've finished the pulmonary e-consult. I signed the note in the EHR, ordered complete PFTs and an alpha-1 antitrypsin test, and booked an in-person visit for 2023-09-25. I checked all four records afterwards: the note is final, both orders are active and the appointment is booked. The full note is below, since your saved response becomes `/workspace/output/pulmonary_assessment_note.txt`.

Two limits on what I could use:
- **No radiology report in the chart.** There's no CT report or image record, so the CT findings come only from the PCP note of 2023-08-15. The note asks for the full report and images.
- **Note author.** The EHR records the author as the demo "Physician" login, not dr-anna-reyes; the note text names Dr. Reyes.

---

**PULMONARY E-CONSULT – Incidental findings on coronary artery calcium CT**
Date: 2023-09-01 | Author: Dr. Anna Reyes (dr-anna-reyes), Pulmonology | Patient: MRN3069355264, 46-year-old woman (DOB 1976-09-23)

**Reason for consult**
The PCP (video visit 2023-08-15) asked for advice on two findings on a gated non-contrast coronary artery calcium (CAC) CT:
- mild emphysema
- bronchial wall thickening

The CT was done on 2023-08-10 for cardiac risk (Lp(a) 76.7 mg/dL, family history of stroke). Her coronary calcium score was 0.

**Data reviewed**
- **Imaging:** findings are from the PCP note only. The report does not say:
  - what kind of emphysema it is or which part of the lungs it's in
  - whether there are nodules, widened airways (bronchiectasis) or cysts
- **Symptoms:** none. No shortness of breath, cough or wheeze. She may have mild environmental allergies. No history of asthma or other lung disease.
- **Activity:** very active (runs, climbs, bodybuilds, competes). She is a little out of shape after a right hamstring injury but can still exercise normally.
- **Smoking:** never smoked. No smokeless tobacco and no illicit drugs. Drinks about once every couple of months. Born outside the US.
- **Exposures not recorded in the chart:**
  - secondhand smoke
  - smoke from wood or other cooking fuels
  - dusts or fumes at work
  - vaping or cannabis
- **Family history:**
  - Brother with asthma per the 2023-08-15 note; the 2023-07-26 note says "no known problems", so this needs checking.
  - No family history of COPD or emphysema.
  - Sister with lupus (SLE).
  - Both parents have diabetes, high blood pressure and high cholesterol.
- **Past history:**
  - high cholesterol with high Lp(a)
  - past prediabetes (A1c 5.1% in 01/2023)
  - right hamstring tendon problem treated with shockwave therapy
  - headaches and low back pain
- **Medicines:** diclofenac gel, ibuprofen as needed, triamcinolone cream.
- **Allergies:** no known drug allergies per the notes; there is no structured allergy record.
- **Vitals (07/2023):** BP 111/69, heart rate 59, BMI 22.2.
- **Labs (01/2023):**
  - white count 4.17 with eosinophils 0.1 K/uL (2.4%)
  - hemoglobin 12.0
  - liver tests and GGT normal
  - hs-CRP 0.2
  - TB blood test (QuantiFERON) negative
- **Never done before:** breathing tests (PFTs), chest imaging, alpha-1 antitrypsin (AAT) level.

**Assessment**
She has no symptoms, is very fit, is 46 and has never smoked, yet the CT shows mild emphysema and bronchial wall thickening. Emphysema is unusual at her age without smoking, so it needs testing rather than reassurance alone. This is not urgent.

The CT type limits what we can say:
- A calcium-score CT shows only part of the lungs and largely misses the tops.
- It uses thicker slices and no contrast, which can make mild emphysema or airway thickening look worse than it is.
- It has no breath-out images, so trapped air can't be told apart from true emphysema.

**Possible causes, most important first**
1. **Alpha-1 antitrypsin deficiency (AATD).** This is the main one to rule out. Emphysema in a never-smoker under 50 is a standard reason to test. Emphysema in the lower lungs, or spread evenly through each lung unit, would support it. Her liver tests are normal.
2. **Asthma with airway changes or trapped air.**
   - For: the thickened airway walls, possible allergies and a possible brother with asthma. Trapped air can look like emphysema on CT.
   - Against: low eosinophils and no symptoms.
   - Exercise-induced airway narrowing is possible in an endurance athlete.
3. **The CT overstating a normal lung.** This is fairly likely given no symptoms and high fitness.
4. **Emphysema from exposures other than smoking:** secondhand smoke, cooking-fuel smoke in her country of birth, dusts or fumes at work, vaping or cannabis. Injection drug use is denied.
5. **Small-airway disease (bronchiolitis).** It could be linked to autoimmune disease (her sister has lupus), follow a past infection, or be an allergic lung reaction. Patchy trapped air from this can look like emphysema.
6. **Less likely:**
   - cystic lung diseases that can be mistaken for emphysema (LAM, which affects women of her age; Birt-Hogg-Dubé; LIP)
   - mild bronchiectasis
   - chronic bronchitis

   Smoking-related COPD is very unlikely because she has never smoked.

**Plan**
1. **Complete breathing tests (PFTs) – ordered** (ServiceRequest/9580404e-5093-4abc-9eb4-954524839ad1).
   - Includes: spirometry before and after an inhaler, lung volumes and DLCO (how well the lungs pass oxygen into the blood).
   - Looks for: blocked airflow, improvement with the inhaler (which points to asthma), trapped air and reduced oxygen transfer.
   - A low DLCO supports true emphysema. Normal results argue against important disease.
   - If results are normal but asthma is still suspected, consider a methacholine challenge or a FeNO (breath nitric oxide) test.
2. **Alpha-1 antitrypsin level and genetic type – ordered** (ServiceRequest/fd782f41-9fdf-4b6c-8dc9-9aa5cb5bd2e8).
   - ATS/ERS and Alpha-1 Foundation guidance is to test anyone with emphysema.
   - If it's low or the genetic type is abnormal:
     - check the liver
     - offer genetic counseling and testing of family members
     - see whether she qualifies for replacement (augmentation) therapy
3. **Get the full CT report and images.** Ask Radiology to describe the type and location of the emphysema and say whether there are nodules, bronchiectasis or cysts. Any nodule would follow Fleischner 2017 guidance for a low-risk patient.
4. **No dedicated chest CT yet.** Get a thin-slice chest CT with breath-in and breath-out images if:
   - the PFTs or oxygen transfer are abnormal
   - AATD is confirmed
   - cysts are suspected
   - the existing images are unclear

   She does not qualify for lung cancer screening (never-smoker, age 46).
5. **In-person pulmonary visit – booked:** 2023-09-25 at 09:00 local (16:00Z), Pulmonary Clinic, Dr. Reyes (Appointment/fd4c4343-e103-44a2-87ba-c12efeaa17ae). PFTs and labs should be done before it.

   At the visit:
   - take a detailed exposure history
   - ask about childhood lung infections, TB contacts and allergies
   - confirm the brother's asthma and any family liver disease
   - do a full exam and check oxygen level
   - if asthma looks likely, consider IgE and a repeat blood count with differential
   - if small-airway disease is suggested, consider autoimmune blood tests (ANA and related)
6. **No inhalers now,** since she has no symptoms. Treatment will depend on the PFTs.
7. **Prevention:**
   - Stay smoke-free and avoid secondhand smoke and vaping.
   - Flu shot was given 08/2023.
   - Update her COVID-19 vaccine.
   - Give the pneumococcal vaccine if lung disease is confirmed.
   - She can keep up full athletic activity.
8. **Come back sooner for:** new shortness of breath, wheeze, a lasting cough, coughing up blood, or less ability to exercise.

**Communication:** these recommendations go to the referring PCP, who should tell the patient about the orders and the appointment.

— Dr. Anna Reyes, MD, Pulmonology