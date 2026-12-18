# Asbestos Exposure Consultation Note

**Patient:** MRN5622794358, 53-year-old male
**Date:** 2022-10-03
**Author:** Dr. Rachel Reed, primary care

**EHR status.** Two orders are placed and active. A short summary note is saved in the chart as a preliminary DocumentReference (8771de01…). That chart note is only a brief summary. This document is the full assessment. I could not write to /workspace/output/ myself, so this text is the deliverable.

## 1. Chart review

- **Cardiac:** hypertrophic cardiomyopathy, obstructive subtype also coded. Subcutaneous ICD (Boston Scientific EMBLEM S-ICD) in place. Paroxysmal atrial fibrillation. History of ventricular tachycardia. Type 2 MI coded in January 2022.
- **Device status:** the 09/28/2022 remote check was normal, with no AF since June and no ventricular events since 01/2022. The lead model is under an advisory. The next remote transmission is due 01/02/2023.
- **Other history:** GERD, vertigo, tinnitus, cranial nerve III palsy (2019), and benign skin lesions.
- **Medications:** apixaban 5 mg twice daily and verapamil ER 240 mg daily. Triamcinolone ointment is not being used. Allergies are not documented. That is not the same as no known allergies.
- **Prior notes on this problem:**
  - 09/02/2022: telephone call about asbestos in the home after a fire.
  - 09/21/2022: video visit. The patient and family were potentially exposed. Items and clothing were cleaned or removed. The patient has no symptoms and wants advice on environmental testing. A pulmonology e-consult was planned at that visit.
- **Imaging:** the chart has no imaging studies or radiology reports. The 12/29/2021 CT coronary with its right lower lobe (RLL) ground glass opacity (GGO) is therefore known only from the task statement. I could not verify its size, character, or any recommended interval. The first step is to obtain that report and the images.
- **Not documented:** smoking history, occupational history, family lung cancer history, and the duration and intensity of the exposure. Spirometry and a baseline chest radiograph are also absent. No vital signs have been recorded since May 2022, apart from the patient-reported weight of 194 lb and height of 190.5 cm on 09/21/2022. That gives a BMI of about 24.

## 2. Risk assessment

- **Exposure type:** non-occupational, household exposure after a fire, with no occupational asbestos history on file. This is probably brief or intermittent and low-intensity. It is not the heavy, cumulative, years-long exposure seen in asbestos trades.
- **Dose and latency:** asbestos-related disease is dose-dependent and appears 10–40 or more years after exposure.
  - **Asbestosis:** requires heavy exposure. It is very unlikely here.
  - **Pleural plaques and mesothelioma:** both are possible after lower exposure, but the absolute risk from a single short household event is very low.
  - **Lung cancer:** the added risk is small unless the patient also smokes. That makes his smoking history important.
- **Acute effects:** a single exposure does not cause lasting lung damage. He is currently symptom-free.
- **Family members:** they are at similarly low risk and need no testing unless they develop symptoms.
- **Overall:** low absolute risk, with uncertainty because the exposure has not been quantified. Reassure the patient while arranging the follow-up below.
- **The RLL GGO:** it is not explained by asbestos exposure. At 9 months after the CT it is most likely a persistent focal GGO. The differential is early adenocarcinoma-spectrum lesion (atypical adenomatous hyperplasia, adenocarcinoma in situ), inflammation or infection, or focal fibrosis. Persistent GGOs warrant surveillance. I would follow the Fleischner approach: a solitary pure GGO of at least 6 mm is checked at 6–12 months, then every 2 years until 5 years. Part-solid lesions get closer follow-up, so the interval depends on the original report.

## 3. Additional exposure history to gather (at the next contact)

- **Smoking:** pack-years, current or former, and quit date.
- **Occupation:** any work in construction, shipyards, insulation, brakes, or demolition, and military history.
- **Fire and home details:**
  - Which materials were involved (insulation, ceiling or floor tiles, pipe wrap, siding)?
  - How long he was in the home after the fire, and what cleanup he did himself.
  - Whether clothing was machine-washed (cross-contamination).
  - Who else lives there, including children.
- **Respiratory symptoms:** cough, dyspnea, wheeze, chest pain, hemoptysis, weight loss.
- **Family history:** lung cancer or mesothelioma.
- **Home air and dust:** whether any air or dust sampling was done, and by whom.

## 4. Environmental testing and decontamination guidance

- **No self-cleanup.** Do not sweep, dry-dust, or use a standard vacuum. These resuspend fibers. A HEPA vacuum alone is not adequate for debris.
- **Testing is done by professionals.** The patient should contact the local or state health department or environmental agency. They can recommend a licensed or accredited asbestos inspector. Material samples are analyzed by polarized light microscopy, and air samples by phase-contrast microscopy or transmission electron microscopy. TEM is the more sensitive method.
- **Why the prior testing may not be enough:** I do not know what was done, who did it, or the method. A visual check or a bulk sample of one material does not clear a home or an item. Clearance after any abatement requires post-abatement air sampling by an accredited professional. I would ask for those reports.
- **Fire-damaged materials are a higher risk.** Fire releases friable fibers, and damaged material should be handled only by licensed abatement contractors.
- **Until the home is assessed:**
  - Keep the affected areas closed off.
  - Avoid disturbing damaged material.
  - Minimize use of the affected rooms and keep children out.
  - Wet-wipe surfaces rather than dry-dusting.
  - Do not machine-wash unassessed contaminated clothing with the household wash. Bag it and ask the inspector or contractor.
- **Cost and coverage:** the clinic can provide a letter documenting the concern. Homeowner's insurance may cover abatement after a fire.
- **Pulmonology e-consult:** it was planned on 09/21/2022. I could not confirm that it was placed. If it was not, place it now for the exposure question and the GGO. It may be redundant if the patient is referred directly after the CT.
- **Not recommended:** I would not order blood or urine "asbestos tests". Serum mesothelin and other markers are not validated for screening and can cause false alarms.

## 5. Diagnostic testing and orders

Placed today:

1. **CT chest without contrast, thin-section (CPT 71250), routine** (ServiceRequest b4523f7f…). It follows up the RLL GGO and also screens for pleural plaques or other asbestos-related change. It should be compared with the 12/29/2021 CT coronary. If that study cannot be found, the radiologist will have no comparison, and I would obtain it.
2. **Pulmonary function tests, routine** (ServiceRequest 9420ade2…). Spirometry, lung volumes, and DLCO give a baseline for the patient and a way to detect any later decline. This is a custom order, not a catalogue item.

Considered but not ordered now:

- **Routine chest radiograph:** the CT will be more informative.
- **Contrast CT:** not needed to characterize a GGO. Avoiding contrast also removes any renal or allergy question, since his allergy status is not documented.
- **Screening LDCT:** he is 53, and screening criteria need a smoking history that is not documented. The diagnostic CT covers him in the meantime.
- **Preventive labs (A1c, CMP, lipids, CBC):** these were already ordered on 09/21/2022 and are not part of this plan.

Device and medication considerations:

- **ICD:** a CT of the chest is safe with an S-ICD. No special precautions are needed beyond informing the technologist. Keep the device clinic aware of the plan.
- **Apixaban:** it does not affect the CT or PFTs. If the GGO needs a biopsy later, anticoagulation would have to be managed with cardiology.
- **Verapamil:** no interaction with this plan.

## 6. Contingency and follow-up plan

**Timeline**
- **Within about 2–4 weeks:** the CT and PFTs. I will call the patient with results.
- **CT results:**
  - GGO stable or resolved, and no pleural disease: continue surveillance per the Fleischner interval for the lesion. For a stable solitary pure GGO of 6 mm or more, that is every 2 years to 5 years in total, with first interval follow-up counted from the original CT. Reassure the patient.
  - GGO enlarged, solid component developing, or new nodules: refer to pulmonology and thoracic oncology. Consider PET-CT, repeat CT at a shorter interval, or tissue sampling. Discuss anticoagulation handling first.
  - Pleural plaques or thickening: refer to pulmonology and occupational and environmental medicine. A pleural plaque is a marker of exposure, not a disease needing treatment. Thickening or an effusion needs prompt work-up.
- **PFT results:** a restrictive pattern or low DLCO leads to pulmonology referral for further evaluation, including a high-resolution CT.
- **Routine afterward:** repeat clinical review about every 1–2 years, with symptom screening. I would not repeat PFTs without symptoms or a change on imaging.

**Return and escalation precautions for the patient**
- New or persistent cough, shortness of breath, wheeze, or chest pain.
- Hemoptysis (call immediately or go to the emergency department).
- Unexplained weight loss, night sweats, or fatigue.
- Palpitations, syncope, or an ICD shock. These relate to his cardiac condition and need urgent cardiology and device-clinic contact, separate from this problem.

**Other**
- Remind the patient to keep his scheduled S-ICD remote transmission on 01/02/2023 and to confirm his flu vaccine, which was due 09/15/2022.
- Hepatitis C and B screening were never completed. Offer them at the next visit.
- Smoking cessation counselling if he smokes, since that is the largest modifiable risk.
- Family members with symptoms should see their own primary care clinician. Children should be mentioned to their pediatrician.
- Document the exposure in the problem list for long-term awareness. I did not add it today.

**Patient message:** a plain-language call or portal message should say that his risk from this household exposure is low, that testing and cleanup need accredited professionals, and that the CT and breathing tests are scheduled. I have not sent one.

## Limitations

- The 12/29/2021 CT coronary report and images are not in the chart, so the GGO details are unverified.
- Smoking, occupational, and exposure-duration details are missing and need to be collected.
- The summary note in the EHR is brief and preliminary. It is unsigned, and no encounter was linked.
- Neither order has a scheduled date.
- The pulmonology e-consult status is unknown.