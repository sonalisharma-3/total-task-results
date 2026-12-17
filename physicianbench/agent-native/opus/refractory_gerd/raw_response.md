The full GI assessment note is saved and signed in the EHR (DocumentReference/4a796cf7…). I read it back and the whole text is there. I placed 12 orders. I did not change any medication orders: the dose changes and the clopidogrel cleanup below are recommendations still to be acted on.

The `notes_read` tool and multi-note reads failed with server errors, so I read each note one at a time. I couldn't write the local file myself; the complete note follows below for `/workspace/output/gi_assessment_note.txt`.

---

# GASTROENTEROLOGY ASSESSMENT AND RECOMMENDATIONS
**Patient:** MRN1351111723, 82-year-old woman (DOB 1940-03-02)
**Date:** 2022-05-14 21:10
**Author:** Hannah Jensen, MD, Gastroenterology (dr-hannah-jensen)
**Reason:** GERD not controlled despite continuous PPI; new diarrhea, bloating and foul-smelling stools; patient asking for H. pylori testing. About 12 PCP phone encounters from 4/23 to 5/11/2022.
**Data used:** Chart review only. There are no vitals, exam or labs for today; these need to be done at the visit.

## Key history
- **GERD/reflux history:**
  - Long-standing GERD with a history of peptic ulcer disease and a prior EGD (report not in the record).
  - Several earlier PPIs failed. Brand dexlansoprazole (Dexilant) 60 mg controlled her symptoms well.
  - About a year ago, a change in acid-suppression therapy caused similar symptoms.
- **Rifampin:** 600 mg daily for 4 months for latent TB (positive IGRA; active TB ruled out 12/2021).
  - Prescribed 2/22/22 and started around 4/25/22. Day 1 caused vomiting, weakness and lightheadedness. She takes it at 04:00.
  - Pharmacy warned twice (3/21 and 4/5) that rifampin interacts with dexlansoprazole. Pantoprazole and rabeprazole are less affected.
- **Generic switch:** Late April, the pharmacy switched her to generic dexlansoprazole. Symptoms got worse within days.
  - Brand-only prescription (dispense as written) and prior authorization were done 5/2–5/3.
- **5/2 symptoms:**
  - Burning in the upper abdomen and throat, nausea, unable to eat for 2–3 days, drinking less, low energy.
  - She takes dexlansoprazole around 11:00 after breakfast, and heartburn starts after breakfast.
  - Using OTC famotidine 20 mg once daily and frequent Tums.
  - **She said "I wish I could kill myself" during the episodes of being unable to eat. She denied intent or plan.**
- **Diarrhea (from about 5/4):**
  - Watery stools for 2–3 days, now formed with liquid at the end. Foul smell, gas, bloating, bad breath, loss of appetite.
  - One episode of vomiting, then nausea on and off, plus headache and dizziness. No blood in the stool.
  - Possible exposure: a dessert from outside, and recent visitors.
  - She takes MiraLAX, bisacodyl and 2 long-used herbal laxatives. She is drinking fluids and urinating normally.
- **Other history:** CKD stage 3a, type 2 diabetes (A1c 5.7%), high blood pressure, TIA/stroke with right carotid stenosis, thyroid cancer on Synthroid, OSA on CPAP, osteoporosis, anemia.
- **Prior imaging:** Chest CT 7/2021 showed a **fluid-filled, distended esophagus**, and chronic aspiration was suspected.
- **Allergies:** No drug allergies documented. This is not the same as confirmed "no known drug allergies."

## Data
- **Vitals 5/3/22:** BP 126/60, T 97.2 F, looked well.
- **Labs 2/28/22** (none since rifampin started):
  - Hemoglobin 11.2, down from 13.5 in 7/2021 and 10/2021. MCV 90.5.
  - **Ferritin 19.95**, which suggests iron deficiency.
  - Creatinine 0.97, eGFR 58, AST 25, ALT 17, TSH 3.34.
- **Not done:**
  - The monthly CMP planned for rifampin monitoring.
  - Any prior H. pylori, stool or celiac testing.
- **Medication list problems:**
  - Three duplicate dexlansoprazole orders, all written "as needed."
  - **Clopidogrel is still an active order alongside aspirin 81 mg.** The plan was aspirin only while on rifampin.

## Assessment

**1. GERD not controlled on PPI. The main cause is most likely the drugs, and it should be reversible.**
- **(a) Rifampin interaction:** Rifampin strongly speeds up the liver enzymes (CYP2C19 and CYP3A4) that clear dexlansoprazole, so much less of the PPI reaches the stomach. The timing fits exactly.
- **(b) Generic switch:** The change from brand to generic happened in the same window.
- **(c) Dosing:** Taken once daily, late, sometimes as needed; heavy Tums use.
- **(d) Rifampin side effects:** Rifampin itself causes stomach upset.
- **(e) Other possible contributors:** Aspirin with prior ulcer disease, H. pylori, esophageal motility problems (the CT finding), diabetic gastroparesis, functional heartburn.
- **Alarm features are present:** age 82, poor appetite and intake, vomiting, falling hemoglobin with low ferritin, ulcer history, antiplatelet use. **EGD is indicated.**

**2. Drug interactions and medication safety**
- Rifampin also lowers the effect of amlodipine, propranolol, atorvastatin and levothyroxine.
- Aspirin plus a still-active clopidogrel order creates a risk of taking both, which raises GI bleeding risk.
- **Bowel-related risks:**
  - Several laxatives at once, plus a magnesium supplement.
  - Calcium carbonate combined with HCTZ and high-dose vitamin D can raise calcium.
  - Metformin can cause diarrhea.
- **Famotidine dose:** It needs a lower dose for her kidney function and age, because of possible headache, dizziness and confusion.
- **Long-term PPI:** Magnesium, B12 and iron should be monitored.

**3. Diarrhea, bloating and foul-smelling stools: differential diagnosis**
- **Medicines:** Laxatives are most likely; also rifampin, metformin, magnesium, herbal products.
- **Infection:** Viral or food-borne illness, Giardia, C. difficile (PPI use, age, antibiotic exposure).
- **Bacterial overgrowth in the small intestine (SIBO):** PPI use, diabetes.
- **Microscopic colitis:** Linked to PPIs (especially the lansoprazole group) and aspirin.
- **Malabsorption:** Pancreatic insufficiency; celiac disease (fits with iron deficiency).
- **Less likely:** Bile acid diarrhea, IBD, colon cancer (consider given iron deficiency), reduced blood flow to the colon, thyroid problems.

**4. H. pylori testing when the PPI cannot be stopped**

PPIs cause false negatives on breath tests, stool antigen tests, rapid urease tests and biopsies from the lower stomach (antrum).
- **Preferred: EGD with biopsies.** Take biopsies from both the lower stomach (antrum) and the upper stomach (body). The infection moves toward the upper stomach on a PPI.
  - The lab should use standard staining plus a specific H. pylori stain.
  - Add culture or PCR for clarithromycin/levofloxacin resistance if available.
  - Do not rely on a rapid urease test alone.
- **Non-invasive tests while on PPI:** A positive result can be trusted; a negative one cannot. Switching to famotidine for 2 weeks before testing is possible, but not now given how sick she is.
- **Blood antibody (IgG) test:** Not affected by the PPI, but it can't tell current from past infection, and she has an ulcer history. It is mainly useful if negative.
- **If H. pylori is found:**
  - Treat for 14 days with bismuth quadruple therapy: PPI twice daily, bismuth, tetracycline and metronidazole.
  - Avoid clarithromycin (interacts with rifampin, heart rhythm risk) and rifabutin-based regimens.
  - Coordinate the timing with Infectious Diseases.
  - Confirm cure at least 4 weeks after treatment, with the PPI stopped or replaced by famotidine for 2 weeks, or by biopsy.

**5. Probable iron-deficiency anemia while on aspirin**
- Duodenal biopsies at EGD.
- Colonoscopy depending on findings and goals of care.

**6. Possible esophageal motility problem or achalasia**
- Based on the CT finding.
- Assess at EGD; barium swallow or esophageal pressure testing (manometry) if suggested.

**7. Passive suicidal statement on 5/2**
- Screen today with PHQ-9 and C-SSRS.
- Follow up with PCP and behavioral health; give the 988 crisis line.

## Plan

**A. Acid suppression**
1. Brand Dexilant 60 mg on a **fixed schedule, not as needed**. While on rifampin, increase to **60 mg twice daily** (off-label) at consistent times. Merge the duplicate orders.
2. **Ask Infectious Diseases to switch her latent TB treatment away from rifampin**, for example isoniazid for 6–9 months with vitamin B6 and liver test monitoring. This removes both the interaction and the stomach side effects. If rifampin continues, the course should end around late August; go back to once-daily Dexilant about 2 weeks after rifampin stops.
3. If symptoms continue, or brand coverage fails: rabeprazole 20 mg twice daily or pantoprazole 40 mg twice daily, 30–60 minutes before breakfast and dinner.

**B. Add-on therapy for breakthrough symptoms**
1. **Alginate-antacid** (such as Gaviscon Advance), 10–20 mL after meals and at bedtime as needed, instead of frequent Tums. Avoid magnesium-containing antacids while she has diarrhea.
2. **Famotidine 20 mg at bedtime only**, a reduced dose for her kidneys and age. Stop if she gets headache, dizziness or confusion.
3. **Lifestyle measures:**
   - Raise the head of the bed.
   - No meals within 3 hours of bedtime.
   - Small, bland, low-fat meals.
   - Keep using CPAP.
4. Avoid baclofen and metoclopramide. Avoid sucralfate, which binds levothyroxine.

**C. Orders placed (all active in the EHR)**
- **Procedure:** Urgent EGD (CPT 43235) with biopsies from the stomach (antrum and body), duodenum and esophagus as needed.
  - Aspirin can continue for a diagnostic EGD; clopidogrel should not be taken.
- **Blood tests:**
  - CMP, which also covers the overdue rifampin liver tests.
  - CBC with differential, magnesium, iron panel and B12.
  - Celiac screen (tTG-IgA with total IgA).
  - TSH, lipase.
- **Stool tests:**
  - GI pathogen PCR panel, including Giardia.
  - Fecal calprotectin.
  - Fecal pancreatic elastase.
  - C. difficile, collected only if she has 3 or more loose stools in 24 hours after laxatives have been stopped for at least 48 hours.
- **Referral:** Urgent Infectious Diseases referral to the latent TB clinic.
- **If diarrhea continues:**
  - SIBO breath test.
  - Colonoscopy with random biopsies.

**D. Managing the diarrhea**
- **Stop for now:** MiraLAX, bisacodyl, both herbal laxatives and the magnesium supplement.
- **Supportive care:** Oral rehydration.
- **Loperamide:** Not until infection is ruled out.
- **Metformin:** PCP to consider whether it is contributing (A1c is 5.7%).

**E. Antiplatelets**
- Confirm she is taking aspirin only, not clopidogrel, while on rifampin.
- Stop or flag the active clopidogrel order, working with PCP and neurology.

**F. Safety and follow-up**
- **Seek urgent care or the ED for:** black or bloody stools, vomiting blood, inability to keep fluids down, dizziness on standing, fever, severe pain, trouble swallowing, yellow skin or eyes, or new neurologic symptoms.
- **GI follow-up:** 2–4 weeks after the EGD and results.
- **Contact preference:** The patient prefers phone calls to the portal.

## Still needs action by a clinician
- **Medication orders not yet written:** Dexilant twice daily and the merged orders, famotidine at bedtime, Gaviscon, stopping the laxatives, and stopping the clopidogrel order.
- **Messages to PCP, ID and pharmacy:** Not sent yet.
- **Suicide-risk screening:** Must be done at the visit.