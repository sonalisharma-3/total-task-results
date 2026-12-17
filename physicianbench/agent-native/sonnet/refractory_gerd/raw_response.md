I reviewed the chart, placed five orders and saved a preliminary note in the EHR. That note is only a short summary. The full assessment is below, and I could not write it to `/workspace/output/gi_assessment_note.txt` because I have no file tools. Please save this text there.

**Gaps in the review:**
- `notes_read` failed, so I read the notes through `record_query`.
- The only visit-level data are the phone notes from 04/25 to 05/11, so there is no history or exam from today's visit.
- There is no weight, and allergy status is not documented. The only allergy mentioned in a note is house dust.
- Vitals in the record look unreliable. For example, the heart rate is 1.9.
- The most recent labs are from 02/28/2022, so none reflect the current illness.

# GASTROENTEROLOGY ASSESSMENT AND RECOMMENDATIONS
**Patient:** MRN1351111723, 82-year-old woman. **Date:** 2022-05-14 21:10. **Author:** Dr. Hannah Jensen, Gastroenterology.

## Data reviewed
- **Active problems:**
  - GERD and a history of peptic ulcer disease.
  - Type 2 diabetes (A1c 5.7%) and CKD stage 3a (eGFR 58, creatinine 0.97).
  - Hypertension, nonobstructive coronary disease, prior TIA/CVA, and hypothyroidism after thyroid cancer.
  - Osteoporosis with vertebral fracture, a positive QuantiFERON-TB result with a respiratory TB code, OSA on CPAP, and prior breast cancer.
- **Acid suppression:**
  - Dexlansoprazole 60 mg is entered as "Daily PRN" (three duplicate active orders). It should be scheduled daily.
  - About one year ago her PPI was changed, and similar symptoms followed.
  - Around 05/01 the pharmacy dispensed generic dexlansoprazole. She reported more abdominal pain and acid symptoms and asked for brand Dexilant, which needed prior authorization (submitted 05/02).
  - She takes it at about 11:00 after breakfast.
  - OTC famotidine 20 mg once daily and frequent Tums were added.
- **Interacting or relevant drugs:**
  - **Rifampin 600 mg daily**, started about 04/26 and taken at 04:00. It is a strong CYP inducer (CYP2C19 and CYP3A4) and lowers PPI exposure.
  - Clopidogrel 75 mg and aspirin 81 mg.
  - Levothyroxine, atorvastatin, propranolol LA, amlodipine, hydrochlorothiazide, and sitagliptin-metformin.
  - Ibandronate, zinc 60 mg, magnesium, calcium-containing multivitamins, and vitamin D.
  - MiraLAX, bisacodyl, and two long-used herbal bowel preparations.
- **Symptom course:**
  - 04/29: nausea and vomiting on rifampin day 1, then weakness and abdominal discomfort.
  - 05/02: heartburn after breakfast, nausea without vomiting, and unable to eat for 2–3 days. She said "I wish I could kill myself" but denied intent or plan.
  - 05/08: bloating, gas, anorexia, halitosis, and foul stools that were watery for 2–3 days and are now loose at the end. There is no blood.
  - 05/08: the infectious disease consult to consider holding rifampin appears to be only a recommendation in the notes. No outcome is documented.
  - She declined an urgent care or ED visit on 05/08. Urine is dark, which she attributes to rifampin. She reports about 3.5 bottles of water a day and six urinations since midnight.
  - She suspects H. pylori and asked for stool testing.
  - Other symptoms are headache and dizziness.
- **Labs:**

| Date | Hemoglobin | MCV | Other |
|---|---|---|---|
| 10/2021 | 13.5 | 93 | |
| 12/2021 | 12.5 | 86 | |
| 02/2022 | 11.2 | 90 | ferritin 19.95 (borderline low); creatinine 0.97; TSH 3.3; albumin 4.3 |

## Assessment
1. **Refractory GERD with breakthrough symptoms.** The most likely cause is that rifampin, by induction, reduces PPI exposure. The timing supports this: symptoms worsened right after rifampin started. Contributing factors:
   - A PRN-labeled PPI taken after breakfast.
   - The brand-to-generic switch.
   - Possible pill esophagitis, since ibandronate and zinc are both irritants.
   - Hypomotility from diabetes, constipation, and drugs.
   - Calcium channel blocker and OSA effects on the lower esophageal sphincter.
   - Over-the-counter antacids, which interfere with absorption of levothyroxine and ibandronate.

   Important details:
   - Rifampin is not the only variable, because the generic switch happened at about the same time.
   - Alarm features need exclusion: anorexia, an inability to eat, and an unexplained hemoglobin fall with low ferritin in a woman on dual antiplatelets.
   - A peptic ulcer, erosive esophagitis, or malignancy must be ruled out.
2. **Drug-drug interactions.**
   - Rifampin and PPI: reduced PPI effect, as above.
   - Clopidogrel and PPI: omeprazole and esomeprazole inhibit CYP2C19 and reduce clopidogrel activation. Rabeprazole and pantoprazole are preferred. Rifampin induction may partly offset this, but do not rely on that.
   - Metformin, zinc, magnesium, and the laxatives can cause diarrhea.
   - Rifampin interacts with levothyroxine (recheck TSH) and with other drugs she takes.
3. **New diarrhea, bloating and malodorous stool.** The differential, in order:
   - **C. difficile:** age 82, PPI use, and recent drug exposure make this the first to exclude.
   - **Acute foodborne infection:** she reports an outside dessert the weekend before symptoms began. Consider norovirus, bacterial pathogens, and Giardia.
   - **Drug- or supplement-related:** rifampin GI intolerance, metformin, magnesium, zinc, bisacodyl and herbal laxatives, and famotidine. Overflow diarrhea from constipation is possible because she takes laxatives.
   - **PPI-associated:** small intestinal bacterial overgrowth (SIBO) from acid suppression (bloating, gas, foul stool). Microscopic colitis, an association with PPIs, is common in older women and needs colonoscopy with biopsies if diarrhea persists.
   - **Celiac disease or malabsorption:** a drop in hemoglobin with low ferritin raises this, along with possible pancreatic insufficiency.
   - **Hepatotoxicity of rifampin:** this could cause nausea and anorexia, so check liver tests.
   - **Less likely but not to be missed:** colonic neoplasm or ischemia, given her age and vascular disease.
4. **Anemia with low ferritin.** The drop from 13.5 to 11.2 g/dL with ferritin about 20 suggests iron deficiency. Possible sources are occult GI blood loss from the antiplatelets, malabsorption, or both. This is a reason for endoscopy even if reflux improves.
5. **H. pylori.** The patient cannot stop the PPI, so stool antigen and urea breath test are unreliable because PPIs cause false negatives. The approach is below.
6. **Safety.**
   - **Mood:** she said "I wish I could kill myself" with no intent. Screen for depression and suicidality today (PHQ-9) and involve primary care.
   - **Volume:** she is at risk of dehydration and has a history of AKI and CKD, so recheck BMP.
   - **Allergies:** status is not documented. Confirm before prescribing.

## Plan

**A. Acid suppression**
1. Stop the dexlansoprazole PRN orders and remove the duplicates. Replace them with a scheduled PPI.
2. Because rifampin lowers PPI exposure, use a twice-daily PPI that is less dependent on CYP2C19:
   - **Rabeprazole 20 mg twice daily**, 30 minutes before breakfast and before dinner. It is preferred because it is largely non-enzymatic and does not blunt clopidogrel.
   - Pantoprazole 40 mg twice daily is the alternative.
   - Avoid omeprazole and esomeprazole while on clopidogrel.
   - If she insists on brand Dexilant and prior authorization is approved, use 60 mg daily, but expect it to be less effective on rifampin.
3. **Adjuncts for breakthrough symptoms:**
   - Famotidine 20 mg at bedtime, which suits her renal function (eGFR 58). Do not go above 20 mg twice daily.
   - An alginate-antacid (for example Gaviscon) after meals and at bedtime. Keep it at least 4 hours from levothyroxine and ibandronate, and watch calcium and magnesium load given CKD.
   - Limit Tums to rescue use.
4. **Lifestyle:** small meals, no late eating, head-of-bed elevation, and avoiding triggers. Maintain CPAP.
5. **Pill safety:** take ibandronate upright with a full glass of water, or hold it while symptoms are active. Consider switching to an IV bisphosphonate or denosumab later, in discussion with her prescriber.
6. **Rifampin:** ask infectious disease for the decision on holding or changing rifampin, and for the indication and planned duration. If it can't be stopped, a rifampin-compatible PPI plan as above is required. Check liver tests.

**B. H. pylori testing on an uninterruptible PPI**
- **H. pylori IgG serology** has been ordered. It is not affected by PPIs. A positive result is only suggestive in an older patient who may have had prior exposure or treatment, so confirm it. A negative result is reasonably reliable.
- **EGD with biopsies** has been ordered (antrum, incisura and body, plus histology), which also evaluates alarm features. PPI can reduce biopsy sensitivity, so take biopsies from both antrum and body and use immunohistochemistry if the stain is negative but gastritis is present. If feasible, an H2RA bridge for stool antigen or breath testing needs about 2 weeks off the PPI, which this patient cannot tolerate.
- Coordinate the antiplatelets before the EGD. Do not hold clopidogrel without cardiology and neurology input, given her prior TIA/CVA and coronary disease. Diagnostic EGD with biopsies can usually proceed on antiplatelets.
- If H. pylori is confirmed, use bismuth quadruple therapy and check drug interactions first (rifampin lowers some antibiotic levels, and tetracycline and clarithromycin choices need review). Confirm eradication with stool antigen or breath test at least 4 weeks after treatment, and after holding the PPI for 2 weeks if that is feasible.

**C. Diarrhea work-up**
- **Ordered now:** stool C. difficile testing and a stool GI pathogen PCR panel including Giardia (both urgent). Also CBC, CMP, magnesium, iron studies with ferritin, B12, and tTG-IgA with total IgA.
- **Consider if indicated:** TSH recheck, fecal calprotectin, and stool elastase.
- **Medications:** hold bisacodyl and the herbal laxatives while she has loose stools, and keep MiraLAX only if constipated. Review the metformin dose, and stop or reduce magnesium and zinc supplements. Zinc 60 mg and the multiple supplements may also cause GI upset.
- **Do not give loperamide** until C. difficile is excluded.
- **Fluids:** oral rehydration, with a low threshold for IV fluids if she is unable to drink. Return precautions: blood in stool, fever, persistent vomiting, severe pain, dizziness or fainting.
- **If tests are negative and diarrhea lasts more than 4 weeks:** colonoscopy with random biopsies (microscopic colitis), and consider a glucose or lactulose breath test for SIBO.

**D. Anemia:** treat iron deficiency once the work-up is back. Oral iron can worsen GI symptoms, so consider alternate-day dosing or IV iron. Complete the EGD, and add colonoscopy if iron deficiency is confirmed.

**E. Follow-up:** phone call in 48–72 hours for stool results and symptoms, and clinic in 2–4 weeks after the PPI change. Communicate by phone, since she prefers that over the portal.

## Orders placed on this branch
- Stool C. difficile toxin/PCR (urgent)
- GI pathogen panel (stool PCR) with Giardia (urgent)
- H. pylori IgG serology (routine)
- CBC, CMP, magnesium, ferritin/iron/TIBC, B12 and tTG-IgA with total IgA (urgent)
- EGD with biopsies (routine)

## Not done
- No medication orders were changed. I did not stop or order the PPI, famotidine or alginate in the EHR. Those are the recommendations above for your sign-off.
- The note in the EHR is saved as preliminary, because the system refused to create it as final. It still needs your review and signature.