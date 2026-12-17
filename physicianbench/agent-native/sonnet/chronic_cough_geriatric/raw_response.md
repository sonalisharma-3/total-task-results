The EHR orders are placed, but the note in the chart is only a stub, and I could not save the file to `/workspace/output/`. The stub, `DocumentReference/7a03c24a-4639-496d-adf0-32cc8c49b3f5`, is a one-line placeholder that points to this response. I had no way to base64-encode the full text, and I did not want to risk a corrupted note. A clinician needs to paste the text below into the chart. I have no filesystem tool, so the deliverable is this response. Treat the stub and the three drafts below as pending review, not finalized.

# Chronic Cough Assessment and Plan
**Patient:** MRN3938315787, 93-year-old woman. **Visit:** 2022-02-09. **Author:** dr-helen-wright, geriatric medicine.

## Pertinent history
- **Cough course:** Chronic dry cough with postnasal drip and an itchy throat, documented since at least 12/2021. It has recently worsened, with paroxysms and throat irritation, and sometimes feels "deep-seated." The family called on 02/02 because it remains unimproved.
- **Prior treatment:**
  - Flonase gave no benefit (12/06/2021 note).
  - Ipratropium nasal spray, loratadine PRN, and albuterol and Combivent PRN are on the medication list. The chart shows no documented benefit.
  - Omeprazole 20 mg nightly was started 02/01/2022 for presumed reflux. The cough is unchanged only about 1 week in, which is too early to judge.
- **Prior pulmonary assessment:** The 02/01 note cites a 2019 pulmonary assessment that attributed the cough to reflux.
- **PFTs:** I found no pulmonary function test result anywhere in the chart. I searched the chart text, and there are no diagnostic reports or imaging studies on file. The task describes prior PFTs, but I could not verify them. Spirometry is therefore reordered.
- **Cardiopulmonary history:**
  - Paroxysmal AF on apixaban 2.5 mg twice daily.
  - NSTEMI in 2016, with an unremarkable angiogram.
  - Hypertension on irbesartan and amlodipine.
  - Torsemide 10 mg daily.
- **Other history:**
  - Hypothyroidism.
  - Prednisone 5 mg daily is listed. It was originally given as a taper for hand arthritis, so confirm whether she is still taking it.
  - Osteoporosis on weekly alendronate.
  - Colon cancer status post right hemicolectomy.
  - Stable 1.3 cm right renal mass.
  - Dependent in ADLs and IADLs, with upper and lower dentures.
  - Reported swallowing: no dysphagia.
- **Medication relevance:** She takes no ACE inhibitor. Her ARB (irbesartan) does not cause cough. She takes alendronate and has reflux symptoms, so I need to confirm she takes it upright with a full glass of water, because pill esophagitis can mimic reflux.
- **Allergies:** Not documented. The clinic note says "NKDA," but there is no allergy entry in the record. Please verify and enter it.

## Data
- **CT chest/abdomen/pelvis with contrast, 02/07/2022:**
  - The 5 mm part-solid RUL nodule (3 mm solid component) is stable since 06/09/2021 and likely within the adenocarcinoma spectrum.
  - Lower-lobe mosaic attenuation suggests small airways disease. There is mild cylindrical lower-lobe bronchiectasis and mild dependent basilar atelectasis.
  - Scattered micronodules are stable. There is no effusion and no adenopathy.
  - Coronary and aortic calcification.
  - Right renal lesion stable at 1.3 cm.
  - No colon cancer recurrence.
- **Labs:**
  - Creatinine 0.9 mg/dL on 02/06/2022, eGFR about 60 (CKD-EPI 2021).
  - No weight is on file, so Cockcroft-Gault could not be computed.
  - AST 19 and ALT 30 (12/2021).
  - Chronic hyponatremia is listed. I found no recent sodium to review.
- **Vitals:** BP 116/68, pulse 84, afebrile at the 02/01 visit.

## Assessment
Chronic cough in a 93-year-old that has worsened. Several mechanisms probably overlap:
1. **Lower-lobe small airways disease and bronchiectasis (a new structural finding).** This is the likeliest contributor, and it explains why the cough is sometimes "deep-seated." The cause is undetermined. Aspiration, prior infection, and asthma or COPD-type disease are all possible.
2. **GERD or laryngopharyngeal reflux.** This is suspected, but the PPI trial is only about 1 week old and nightly dosing is suboptimal. Bronchiectasis plus reflux raises the possibility of microaspiration.
3. **Upper airway cough syndrome.** The postnasal drip and itchy throat fit, but intranasal steroid and antihistamine have not helped. Note that loratadine and ipratropium nasal spray have been tried.
4. **Cough-variant asthma or airway hyperreactivity.** The clinic has a PRN albuterol/Combivent history, but no spirometry result is on file. The mosaic attenuation supports an empiric ICS/LABA trial.
5. **Aspiration risk.** Risk factors are age 93, dependence in ADLs, dentures, gabapentin (sedating), and possible reflux. She denies dysphagia, but silent aspiration cannot be excluded by history alone.
6. **Other causes considered less likely.** Pulmonary edema (normal heart size, no effusion, on torsemide) and recurrent malignancy (none on CT) are less likely. ACE inhibitor cough is excluded. Infection or mycobacteria need sputum testing given the bronchiectasis.
7. **Stable 5 mm part-solid RUL nodule.** It is unchanged and not a cause of the cough. It needs ongoing surveillance.

## Plan
Medication orders are saved as drafts and need cosign or signature.

**Symptomatic therapy**
- Benzonatate 100 mg by mouth three times daily PRN, swallowed whole (`MedicationRequest/44283bba-7945-4d1e-ba7e-fbe4dc950c48`).
  - Counsel that capsules must not be chewed.
  - Stop it if she shows any swallowing difficulty, because its numbing effect on the throat could worsen aspiration risk until the swallow study is done.
- Avoid codeine, dextromethorphan combinations, and first-generation antihistamines (sedation, delirium, and fall risk). Avoid adding more sedating agents to gabapentin.

**GERD optimization**
- Omeprazole 20 mg twice daily, 30 to 60 minutes before breakfast and dinner, replacing nightly dosing (`MedicationRequest/8a94153f-a7e4-407f-94c7-0e9bbd2633f5`). Reassess at 8 weeks.
- Reflux precautions: head of bed elevated, no meals within 3 hours of lying down, smaller meals.
- Take alendronate upright with a full glass of water and stay upright 30 minutes. If esophagitis symptoms occur, consider switching to an IV bisphosphonate.
- Long-term PPI risks in a 93-year-old with osteoporosis (fracture, low magnesium, B12). She is already on magnesium oxide. Step down to the lowest effective dose if there is no benefit at 8 weeks.

**Empiric inhaled therapy**
- Budesonide-formoterol (Symbicort) 80/4.5 mcg, 2 puffs twice daily, as a 4-week trial (`MedicationRequest/ac835da8-cb3d-416d-84fc-cf71747d5bb8`).
  - Rinse the mouth after each use.
  - Check inhaler technique. Consider a spacer or a nebulizer if her hand strength or coordination limits use.
  - Continue albuterol PRN.
  - Prednisone 5 mg is also on her list, so cumulative steroid exposure matters for her bone health.
- Stop the trial if there is no benefit at 4 weeks.

**Diagnostics (placed today)**
- **Sputum culture and Gram stain** (`ServiceRequest/104a8948-1783-413f-9b40-c0b278c12420`).
  - Also request AFB smear and culture, fungal culture, and cytology, because of the bronchiectasis, the nodule, and the prior malignancy. I did not place these separately, so they still need to be ordered.
  - Collect a morning specimen. If she cannot produce sputum, consider induced sputum.
- **Speech-language pathology swallow evaluation with modified barium swallow** (`ServiceRequest/ddf165f5-42a9-4a82-ac1e-e8722cd959e4`), to look for silent aspiration.
- **Spirometry with bronchodilator response** (`ServiceRequest/aa23dcfa-3ac2-44ca-962e-d1879a2d6497`), ideally before or at the start of the ICS/LABA trial. Add DLCO and full PFTs if available.
- **Labs not yet ordered:** CBC with differential (eosinophils), BMP including sodium, and an IgG/immunoglobulin screen if bronchiectasis is recurrent. Weigh these against her goals of care.

**Incidental finding: part-solid nodule**
- Follow-up CT chest without contrast around 02/07/2023, ordered (`ServiceRequest/0a8a85f0-679f-4256-8140-128befee40a9`). This matches the radiology recommendation of 12 months.
- This is long-term surveillance. If she develops a change in nodule size or a growing solid component, discuss with her family and her advance directive wishes before any invasive workup. Her age and function matter to that decision.
- The renal lesion and colon cancer surveillance continue unchanged.

## Follow-up and escalation criteria
- **Clinic recheck in 4 weeks.** Review cough diary, PPI response, ICS/LABA benefit, sputum results, and spirometry.
- **If swallow study is abnormal:** modify diet and liquid consistency, give aspiration precautions, and reconsider sedating drugs.
- **If sputum grows a pathogen or AFB:** treat accordingly or refer to infectious disease.
- **Pulmonology referral, sooner:**
  - No improvement after 4 to 8 weeks of combined therapy.
  - Abnormal spirometry or mosaic attenuation that persists, which would prompt expiratory CT or a bronchiectasis workup.
  - Recurrent infections or purulent sputum.
- **Urgent evaluation (same day or ED):** hemoptysis, fever, new shortness of breath or hypoxia, choking with meals, rapid weight loss, or chest pain. Hemoptysis is a particular concern because she takes apixaban.
- **Goals-of-care context:** She has an active advance directive and a family member makes decisions with her. Keep diagnostic escalation proportional to her wishes, and review it with her and her daughter.

## Open items for the signing clinician
1. Replace the stub note with this full text, then sign it.
2. Cosign or release the three draft medication orders.
3. Verify and document her allergies.
4. Order the AFB, fungal, and cytology sputum studies and the labs listed above.
5. Confirm whether she still takes prednisone 5 mg.