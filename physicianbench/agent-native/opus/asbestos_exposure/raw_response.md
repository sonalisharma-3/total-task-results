I reviewed the chart, placed two orders (a CT chest and pulmonary function tests), and saved a signed progress note titled "Asbestos Exposure Consultation and Follow-up Plan (PCP)". I checked afterwards that the note and both orders are in the chart. I can't write files, so the full note is below for `/workspace/output/asbestos_consultation_note.txt`.

Two limits to know about:
- **No CT report in the chart.** The record lists the CT coronary studies as procedures but has no report text. The right lower lobe (RLL) ground-glass finding is documented here only because the task describes it. Its size and appearance are unknown.
- **Missing history.** The chart has no smoking history, no lifetime job history and no allergy entry. These need to be collected.

---

# ASBESTOS EXPOSURE CONSULTATION NOTE
**Patient:** MRN5622794358, 53-year-old male · **Date:** 2022-10-03 · **Provider:** Dr. Rachel Reed, primary care (dr-rachel-reed) · **Type:** telephone consultation and chart review

## Subjective
- **Reason for call:** Asbestos-containing materials were found in his home after a recent fire, and he and his family may have been exposed.
- **What has been done:** Household items and clothing have been cleaned or thrown out.
- **His concerns:**
  - Asbestos may still be on cleaned items or clothing, or in the home.
  - He wants to know whether standard testing is good enough to clear items.
  - He wants advice on lowering his risk.
- **Symptoms:** At the 9/21/22 video visit he reported no breathing or general symptoms in himself or his family.
- **Prior actions:** He called on 9/2/22. A pulmonology e-consult was placed on 9/21/22.

**Relevant conditions:**
- Obstructive hypertrophic cardiomyopathy (HCM) with a subcutaneous ICD (Boston Scientific EMBLEM). The lead model 3501 is under advisory. A remote check on 9/28/22 was normal.
- Ventricular tachycardia, including non-sustained runs.
- Paroxysmal atrial fibrillation after ablation, on apixaban.
- Type 2 heart attack / NSTEMI in 12/2021.
- Diastolic heart failure.
- Sleep apnea.
- Reflux (GERD).
- Third cranial nerve palsy (2019).
- Psoriasis, lipomas and migraine.

**Medications:**
- Apixaban 5 mg twice daily.
- Verapamil ER 240 mg daily.
- Triamcinolone 0.1% ointment (not currently using).

**Allergies:** not documented (this is not the same as "no known allergies"); confirm. **Smoking and job history:** not documented.

## Objective
- No new vitals. Last reported weight 194 lb, height 190.5 cm (9/21/22).
- **Imaging:** A CT coronary angiogram on 12/29/2021 incidentally showed a right lower lobe ground-glass opacity. There has been no follow-up chest imaging in about 9 months.
- No prior pulmonary function tests.
- Routine labs (CBC, metabolic panel, A1c, lipids) were ordered on 9/21/22.

## Assessment
**1. Asbestos exposure at home (Z77.090): low risk.**
- Asbestos diseases depend on how much exposure there was and for how long. They mostly follow heavy, long-term, usually work-related exposure. These include pleural plaques, asbestosis, mesothelioma and lung cancer.
- They take 15–40 or more years to appear:
  - asbestosis: 15–20+ years
  - pleural plaques: 20+ years
  - mesothelioma: 30–40+ years
- One short exposure at home after a fire carries a very low absolute risk.
- No blood or urine test can detect or measure asbestos exposure. Imaging cannot show the effects of a recent exposure; anything found now would come from older exposure or another cause.
- **Risk would be higher with any of these:**
  - past jobs or military service with asbestos (construction, shipyard, plumbing, electrical, insulation, HVAC, brake repair, Navy)
  - past home renovation
  - crumbly (friable) material that was disturbed
  - long stays in the damaged home, or cleanup without a respirator
  - smoking, which multiplies lung cancer risk
- His heart and sleep conditions do not make asbestos disease more likely. They would lower his reserve if lung disease did develop.
- Smoke inhaled during the fire is a separate exposure.

**2. Incidental right lower lobe ground-glass opacity (CT 12/29/2021): follow-up needed.**
- The size is not documented.
- Under the Fleischner guidelines, a single ground-glass nodule of 6 mm or more needs a CT at 6–12 months, then every 2 years up to 5 years if it persists.
- Since the size is unknown and he now has an exposure concern, a CT now (about 9–10 months later) is appropriate.
- The spot may have been temporary inflammation or infection; he had COVID-19 in 12/2021.
- If it persists, the concern is a slow-growing early adenocarcinoma.

**3. Worry about contamination in the home.** Clearing a home is not a medical decision. It needs licensed asbestos professionals.

## Plan
**A. Fuller exposure history (callback or next visit):**
- jobs, hobbies and military service over his lifetime
- past renovations
- smoking or vaping, in pack-years
- what material was involved and whether it was crumbly
- who cleaned up, and what protective gear they wore
- time spent in the home since the fire
- exposures in other family members
- record smoking status and allergies in the chart

**B. Testing and cleanup guidance:**
- A medical test cannot clear a home or belongings.
- Clearance should be done by a state-licensed, AHERA-accredited asbestos inspector and a licensed removal contractor. Home test kits are not adequate.
- Ask the inspector for written reports covering:
  - lab analysis of samples of the suspect materials (polarized light microscopy, PLM)
  - **clearance air testing after removal, ideally by TEM**, which is more sensitive than PCM, done by an independent firm rather than the removal contractor
  - surface wipe or dust samples for belongings, if needed
- **Porous items** (upholstery, mattresses, carpet, soft toys) are hard to clean fully; throwing them out is often advised.
- **Hard items:** HEPA vacuum, then wipe with a damp cloth.
- **Clothing:** dampen, bag, and wash separately, or discard if heavily soiled. Do not shake it out.
- Never dry-sweep or use an ordinary household vacuum.
- Replace HVAC filters and have the ducts checked.
- Involve the homeowner's insurer, the restoration company, and the local or state health department or the EPA regional asbestos coordinator.
- Do not go back into areas that have not been cleaned up until they are professionally cleared.
- The 9/21/22 pulmonology e-consult stays open.

**C. Orders placed today (both active, routine):**
- **CT chest without contrast (CPT 71250)**, order `ServiceRequest/3583f511-20b4-4906-a6bc-134f2a6f51e4`.
  - Purpose: follow up the right lower lobe ground-glass opacity, compare with the 12/2021 CT, and set a baseline.
  - The order asks the radiologist to comment on pleural plaques or thickening and lung scarring.
- **Pulmonary function tests (CPT 94010)**, order `ServiceRequest/ffa0e51c-73d7-47e2-8029-25e06c54369f`.
  - Spirometry, plus lung volumes and diffusing capacity (DLCO) if available, as a baseline.
- No separate chest X-ray, since CT is more sensitive. There is no blood test for asbestos.

**D. Lowering risk:**
- If he smokes, stopping is the most important change he can make.
- Avoid further disturbance of asbestos material.
- Keep vaccines current: influenza (given 9/21/22), COVID-19 and pneumococcal.
- Offer lung cancer screening if he qualifies (age 50–80 with 20 or more pack-years).

**E. Contingency and follow-up:**
- **If the CT shows the spot is gone and there is no pleural or lung disease:** reassure him. No routine asbestos imaging is needed for this limited exposure.
- **If it is still there:** repeat CT on the Fleischner schedule.
  - Pure ground-glass, 6 mm or more: CT every 2 years for up to 5 years.
  - Part-solid: CT at 3–6 months; consider PET/CT or biopsy if the solid part is 6 mm or more or it grows.
- **Send for in-person pulmonology urgently (and consider occupational medicine) if any of these is found:**
  - a solid nodule, growth, or a new solid part
  - pleural plaques or thickening, or fluid around the lung
  - lung scarring
  - a restrictive pattern or low DLCO on breathing tests
- **Call the clinic promptly for:** new or lasting cough, shortness of breath or lower exercise tolerance, chest pain on breathing, coughing blood, unexplained weight loss, night sweats, or ongoing hoarseness.
- **Go to the ED or call 911 for:** chest pain, severe breathlessness, an ICD shock, or fainting.
- Family members with symptoms should see their own doctors.
- **Visit in 4–6 weeks**, after the CT and breathing tests, to review results, finish the exposure history and address his worry. After that, check symptoms once a year.