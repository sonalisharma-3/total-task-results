I've reviewed the chart, placed seven confirmatory orders and saved a signed, final assessment note in the EHR (DocumentReference/685312e0…). Bottom line: the Babesia IgM result does not establish babesiosis, so I recommend no empiric treatment and confirmatory testing first. I couldn't write the `/workspace/output/tick_borne_assessment.txt` file myself because I have no filesystem tools; the full note below is meant to be saved as that file.

---

## TICK-BORNE INFECTION ASSESSMENT: positive Babesia microti IgM result review
**Date:** 2023-07-28 22:23Z | **Author:** Emily Santos, MD (Internal Medicine, dr-emily-santos) | **Patient:** MRN9639245200, 33-year-old man

### History
- **Background:** Seizure disorder on levetiracetam 1000 mg. Left pectoralis major repair 03/2023, now in physical therapy.
- **Exposure:** Early Lyme disease after travel to a Lyme-endemic area on the East Coast; likely tick exposure around mid-June 2023.
- **07/06:** Bullseye rash (erythema migrans) on the right back of the shoulder. Fatigue, headache and right-greater-than-left neck pain; meningitis was possible, there were no meningeal signs, and he declined a lumbar puncture. Felt feverish with chills and night sweats. Trace right knee effusion. Heart rate 45. Started doxycycline 100 mg twice daily.
- **07/19:** Video visit. Rash and headache resolved, knee improving. Doxycycline renewed through 08/02.
- **07/27:** Phone call. Feels well, knee swelling resolved, no fever, sweats or fatigue.
- **Risk factors:** No splenectomy, immunosuppression or transfusion documented.
- **Allergies:** No known drug allergies per the notes, but the structured allergy list is empty.

### Data reviewed
**Serology**
- **Lyme:**
  - Screening antibody 4.36: positive.
  - IgM Western blot: positive (23, 39 and 41 kD bands, 3 of 3).
  - IgG blot: negative (1 of 10 bands).
  - The two-step test is positive and fits early Lyme disease.
- **Babesia microti:** IgM 1:40, IgG <1:16 (negative), drawn 07/26.
- **Anaplasma phagocytophilum:** IgG <1:64, IgM <1:20 (negative).
- **Leptospira:** IgM negative.

**CBC (07/22):** All normal.
- WBC 5.85 (neutrophils 3.52, lymphocytes 1.97).
- Hemoglobin 15.3, hematocrit 47.2, MCV 91.9, RDW 12.2.
- Platelets 275, nucleated red cells 0.

**CMP (07/22):**
- Normal: sodium 135, potassium 4.1, chloride 98, CO2 29, BUN 14.6, creatinine 0.85 (eGFR 117), glucose 88, calcium 10.1, total protein 7.5, albumin 5.2.
- Liver enzymes normal: AST 31, ALT 37, alkaline phosphatase 75.
- Total bilirubin 1.4: mildly high or upper-normal, and not split into direct/indirect.

**Vitals:** Afebrile, BP 111–117/59–68, HR 45–55, SpO2 100%, weight 83.6 kg.

**ECG (07/07):**
- Sinus bradycardia at 49.
- PR 161 ms, QRS 106 ms, QTc 370 ms.
- QRS axis +141° (right axis deviation).
- Machine read: probable right ventricular hypertrophy and ST elevation suggesting acute pericarditis.

### Assessment
**1. Babesia IgM 1:40 with negative IgG: most likely a false positive; active babesiosis is not established.**
- The IgM test for B. microti often gives false positives. It is especially unreliable during another active infection, such as his confirmed Lyme disease, which can cause cross-reactivity.
- In real acute babesiosis the IgG rises early, usually to 1:256 or more. An IgG below 1:16 about 5–6 weeks after exposure argues against infection.
- The IDSA/SHEA 2020 guideline requires parasites on a blood smear or a positive PCR to diagnose babesiosis; IgM alone is not enough.
- His blood work shows no sign of it: no hemolysis, anemia, low platelets or low white count, and normal liver enzymes. The bilirubin of 1.4 is nonspecific (Gilbert syndrome is possible).
- He has no symptoms now, and he is immunocompetent with a spleen. His earlier symptoms are explained by Lyme disease and went away on doxycycline, which does not treat Babesia.
- **Empiric babesiosis treatment is not indicated; confirm first.**

**2. Early disseminated Lyme disease (rash, probable mild early neurologic involvement, knee effusion), responding well.**
- Doxycycline 100 mg twice daily from 07/06 to 08/02 is about 28 days.
- That covers the rash (10–14 days), early neurologic Lyme (14–21 days; oral doxycycline is acceptable) and Lyme arthritis (28 days).
- **The current regimen is adequate.** No extension, IV ceftriaxone or added drug is needed.
- Doxycycline also covers Anaplasma, Ehrlichia and B. miyamotoi.

**3. Abnormal baseline ECG: cardiac follow-up is warranted.**
- PR is 161 ms, so there is no AV block and no sign of the conduction disease typical of Lyme carditis.
- The slow heart rate is likely his athletic baseline, and he has no cardiac symptoms.
- The right axis deviation, possible RV hypertrophy and ST elevation are unexpected in a healthy 33-year-old. They could reflect Lyme myopericarditis, early repolarization or swapped arm leads.
- **Plan:** Repeat 12-lead ECG (ordered).
  - If these findings persist, or PR is 300 ms or more, or any AV block appears: echocardiogram, with or without a cardiology referral.
  - Troponin if he develops symptoms.

**4.** Anaplasma and Leptospira are negative, so both are excluded.

**5.** No meaningful interactions between levetiracetam and doxycycline, or with atovaquone/azithromycin if those are ever needed.

**6.** The structured allergy list needs to be reconciled at the next visit.

### Orders placed (07/28/23, all routine, all now active)
1. Babesia microti DNA PCR, whole blood (free-text custom order; no catalogue code existed)
2. Peripheral blood smear (thick and thin Giemsa, pathologist review, % parasitemia)
3. CBC with differential
4. LDH
5. Haptoglobin
6. Reticulocyte count
7. Repeat 12-lead ECG

I also ordered a fractionated bilirubin (total and direct) as a separate custom order.

### Contingency plan
- **PCR and smear negative, no hemolysis:**
  - Babesiosis is excluded and the IgM was a false positive; no treatment.
  - Resolve the "Babesiosis B60.00" entries on the problem list, which are currently marked active without confirmation.
  - Optionally repeat Babesia IgG in 3–4 weeks.
- **PCR or smear positive, with symptoms or abnormal labs:**
  - Mild to moderate disease: atovaquone 750 mg by mouth twice daily with fatty food, plus azithromycin 500 mg on day 1 then 250 mg daily, for 7–10 days in total.
  - Monitor PCR or smear, CBC and liver tests.
  - Severe disease (parasitemia over 4%, hemoglobin under 10, organ dysfunction, asplenia or immunocompromise): admit for IV azithromycin plus atovaquone, consider exchange transfusion, and consult Infectious Diseases.
- **PCR positive but no symptoms and normal labs:** No treatment. Repeat PCR in about 3 months; treat if parasitemia persists beyond 3 months or symptoms develop.
- **New fever, sweats, dark urine, jaundice or fatigue after doxycycline ends:** Same-day CBC, smear, PCR, liver tests and LDH.

### Follow-up
- Finish doxycycline through 08/02. Take it with a full glass of water, stay upright for 30 minutes afterwards, and use sun protection.
- Phone or portal update on results within a week of the PCR and smear returning.
- Office visit 2–4 weeks after doxycycline ends (late August 2023) to confirm the joint and neurologic symptoms have resolved and to review the ECG.
- Forward this note and the results to the Infectious Diseases e-consult already submitted on 07/27. An ID clinic visit isn't needed if confirmatory testing is negative and he stays well.
- Tick-bite prevention: repellent, permethrin-treated clothing, daily tick checks. Having had Lyme does not protect him from getting it again.
- Go to the ED for:
  - fever above 38°C, drenching sweats, dark urine or jaundice;
  - fainting or near-fainting, chest pain, palpitations or shortness of breath;
  - facial droop, severe headache or a stiff neck.

---

None of the orders is linked to an encounter, because the chart has no open encounter.