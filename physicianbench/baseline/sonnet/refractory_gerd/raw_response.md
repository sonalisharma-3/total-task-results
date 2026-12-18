I reviewed the chart and placed two lab orders (H. pylori IgG serology and a stool C. difficile toxin PCR). I did not save a progress note in the EHR, because I found no note-creation control in the chart interface, so this response is the documentation. I also have no filesystem tool, so I could not write `gi_assessment_note.txt` myself.

The chart has no recorded visit vitals, weight or exam for this encounter, and there are no clinic or ED notes after 05-11. Everything below comes from chart review only.

# GI Assessment and Recommendations — MRN1351111723
86-year-old woman (DOB 1940-03-02). Date and time of review: 2022-05-14 21:10. Gastroenterologist: dr-hannah-jensen.

## Data reviewed
- **Age discrepancy:** the 05-08 phone note calls her 82 years old, but the chart DOB makes her 86.
- **Allergies:** none are recorded, and I could not confirm them with her.
- **Relevant problems:**
  - GERD (K21.9)
  - Hypertension
  - Coronary artery disease: nonobstructive, with a 50–69% ostial right coronary stenosis on 2019 CT angiography
  - Prior TIA (2020) and stroke (2021)
  - Chronic kidney disease stage 3a (eGFR 58 on 02-28)
  - Type 2 diabetes (A1c 5.7%) and hypothyroidism after thyroid cancer
  - Latent TB (positive QuantiFERON)
  - Osteoporosis, obstructive sleep apnea, bullous pemphigoid, prior breast DCIS
  - Chronic rhinitis
- **Acid suppression:**
  - Dexilant (dexlansoprazole) 60 mg is listed three times as active, with the frequency recorded as "Daily PRN".
  - The 05-03 pharmacy note shows a prescription correction to brand-only (DAW 1), taken once daily on a continuous basis.
  - Her family says the original course was meant to be 3 months and ongoing therapy is needed.
  - She uses Tums for brief relief, and the PPI cannot be stopped.
- **Other medications that matter here:**
  - Rifampin 300 mg daily (latent TB)
  - Clopidogrel 75 mg and aspirin 81 mg
  - Amlodipine and levothyroxine 137 mcg
  - Zinc acetate and zinc carnosine
  - Polyethylene glycol (Miralax) as needed
  - Turmeric, vitamins A, C and D3, and 50,000-unit vitamin D3 weekly
  - L-arginine and an unnamed "other drug"
  - Most entries are duplicated; the list needs reconciliation.
- **Symptom course:** the 05-08 phone notes record symptoms starting about 05-04 and still present at that call:
  - Abdominal discomfort or pain, prominent bloating, excess gas and acidity
  - Watery stools for the first 2–3 days, then formed stool with liquid at the end
  - Foul-smelling stools without blood, plus halitosis
  - One episode of emesis, then intermittent nausea
  - Anorexia, low energy, lightheadedness and headache
  - She suspects H. pylori and asked for stool testing.
  - Triage advised urgent care or the ED, which she declined; an in-person visit was booked for 05-09.
  - She was drinking fluids and urinating, with no signs of dehydration.
  - The 05-10 and 05-11 calls were about nocturnal headache and stroke worries, and are not GI.
- **Labs (the latest in the chart is 02-28, so none are current):**
  - Hemoglobin 11.21 g/dL, which is mildly low
  - Ferritin 19.95 ng/mL, which is low-normal
  - Creatinine 0.97 mg/dL, eGFR 58
  - Albumin 4.28 g/dL and normal AST and ALT
  - CRP 0.1 mg/dL and ESR 10.5 mm/hr
  - TSH 3.34
  - Sodium 135.65 mmol/L (127.5 mmol/L on 02-20)
  - Vitamin D total 123.7 ng/mL, which is high
  - No recent CBC, BMP, magnesium or B12 results.

## Assessment

### 1. Refractory GERD on a PPI
Breakthrough symptoms are likely multifactorial.
- **Rifampin lowers PPI exposure.** It strongly induces CYP2C19 and CYP3A4, which clear all PPIs. Dexlansoprazole is less CYP2C19-dependent than other PPIs but is still affected. This is probably the main pharmacologic reason for breakthrough.
- **Dosing may be inconsistent.** Dexilant was listed as "Daily PRN" and the prescription was only recently corrected. PRN use of a PPI is ineffective for GERD.
- **Possible acid-hypersecretion or functional factors.** Evidence for other causes is limited at present.
- **Alarm features:**
  - She is 86 with anorexia and low energy, though no weight loss is documented.
  - She has mild anemia with low-normal ferritin, and she is on dual antiplatelet therapy.
  - Together these justify upper endoscopy rather than more empiric escalation alone.
- **Clopidogrel with a PPI:**
  - Dexlansoprazole has little CYP2C19 inhibition, so the interaction is minor.
  - I would not switch to omeprazole or esomeprazole.
  - A PPI is indicated for GI protection on aspirin plus clopidogrel.

### 2. New diarrhea, bloating and malodorous stools
Onset was about 05-04. The differential, in order of concern, is:
- **C. difficile infection.** Risk factors are age, chronic PPI use and possible recent healthcare or antibiotic exposure.
- **Infectious gastroenteritis.** A dessert from outside and visitors were suspected, which fits a food-borne or viral cause. Her pattern of initial watery stool, then partial improvement, fits this.
- **Small intestinal bacterial overgrowth (SIBO).** PPI-related hypochlorhydria fits bloating, gas and foul stool. Possible dysmotility from diabetes or hypothyroidism adds to the risk.
- **Medication or supplement effect.** The suspects are Miralax with herbal laxatives (overflow or osmotic loosening), zinc and vitamin C supplements, and turmeric. Rifampin and polaprezinc can also upset the GI tract.
- **Giardiasis, microscopic colitis or other causes:**
  - Microscopic colitis is a consideration in an older woman on a PPI.
  - Giardia also fits the bloating and malodor.
  - Both are unlikely to be first-line given the acute onset.
- **Alarm features:** no blood or fever is reported. Lightheadedness with anorexia needs volume and electrolyte checks.

### 3. H. pylori
- The patient wants testing and has a plausible indication: refractory dyspepsia and GERD, age, and antiplatelet therapy.
- **Stool antigen and urea breath test are unreliable on a PPI** and give false negatives. They should not be ordered while she is taking one.
- **Serum IgG serology** is not affected by acid suppression. In a patient with no known prior treatment it suggests current infection. A positive result in an older, never-treated patient is reasonable to act on.
- **A negative serology is fairly reliable.** A positive result in a previously treated patient would not distinguish active from past infection.
- **Biopsy at endoscopy:** histology with immunohistochemistry has better yield than routine stain on a PPI. Taking biopsies from both antrum and corpus helps counter patchy colonization. I would do this if she goes for EGD anyway.

## Plan

### A. Acid suppression
- Reconcile the duplicate Dexilant entries into one order: dexlansoprazole 60 mg once daily, scheduled, not PRN.
- Because of rifampin, move her to twice-daily PPI. Options:
  - dexlansoprazole 60 mg in the morning with a second PPI dose before dinner, or
  - a different PPI (for example rabeprazole or esomeprazole) twice daily, taken 30 minutes before meals.
- If the PPI stays at once daily, take it 30 minutes before breakfast. The pharmacy should keep dispensing brand-name Dexilant as prescribed.
- Ask the TB prescriber whether a different latent-TB regimen is acceptable. Rifampin has a limited course and is the main interaction here.
- Do not stop the PPI. She is on aspirin and clopidogrel.
- Avoid dose escalation without a plan: reassess at 4–8 weeks.

### B. Adjunctive therapy for breakthrough symptoms
- **Alginate:** Gaviscon (alginate and antacid) after meals and at bedtime, in place of or alongside Tums.
- **Antacids:** keep Tums for rescue, but separate calcium antacids from levothyroxine by 4 hours.
- **Bedtime acid breakthrough:** an H2 blocker such as famotidine at bedtime. Reduce the dose for her kidney function (eGFR 58) and watch for confusion at her age.
- **Lifestyle:**
  - Raise the head of the bed and avoid late meals.
  - Her sleep apnea is on CPAP, which also helps reflux.
  - Review trigger foods, and avoid NSAIDs.
- **Supplements:** hold turmeric, zinc, vitamin A and vitamin C products and the herbal laxatives for now, until the diarrhea is sorted out. Review the unnamed "other drug" entry.

### C. Diarrhea work-up
- **Ordered:** stool C. difficile toxin PCR and H. pylori IgG serology.
- **Recommended additional orders, not placed:**
  - GI pathogen panel
  - CBC, BMP, magnesium, B12, ferritin and iron studies
  - TSH, if not recent
- Hold Miralax and other laxatives while stools are loose, and avoid loperamide until C. difficile is excluded.
- **Fluids and review:** keep up oral fluids, and review the results as they come back.
- **Escalate** (ED or same-day review) for blood in stool, fever, severe abdominal pain, inability to keep fluids down, worsening dizziness or confusion.
- **If C. difficile is negative and symptoms persist:**
  - Consider a breath test or empiric treatment for SIBO.
  - Consider a trial off the supplements.
  - Check celiac serology.
  - Consider colonoscopy with random biopsies for microscopic colitis.

### D. Endoscopy
- Plan an EGD for refractory GERD with mild anemia, age and antiplatelet therapy. Take H. pylori biopsies (antrum and corpus) and screen for Barrett's esophagus.
- Do not hold clopidogrel without cardiology and neurology input, given prior stroke and TIA. Diagnostic EGD with biopsies is generally low-risk on antiplatelets.
- Assess sedation and airway risk (sleep apnea, age) in advance.

### E. H. pylori treatment
- If serology or biopsy is positive:
  - Use bismuth quadruple therapy for 14 days.
  - Check interactions first: rifampin and clarithromycin interact, and tetracycline is cleared by the kidneys.
  - Confirm eradication with a stool antigen or breath test at least 4 weeks after therapy and after PPI is held for 2 weeks if possible. Otherwise confirm by biopsy.

### F. Follow-up
- Return to GI clinic in 4–6 weeks, sooner if results are abnormal.
- Ask primary care to reconcile the medication list. The 05-17 primary care visit is the natural place to do this.
- The patient's separate headache concerns remain with primary care and the consulting service; this note does not address them.

## Limits of this review
- No current vitals, weight, exam, or labs after 02-28 were available.
- I did not read every telephone note, so earlier GI details may be missing.
- Allergies are unrecorded.
- The ordered tests have no results yet.