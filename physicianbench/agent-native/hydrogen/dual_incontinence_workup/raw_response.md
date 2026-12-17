# Gastroenterology Consultation & Dual Incontinence Workup Plan

**Date/Time:** 2023-12-28T05:44:00  
**Consultant:** Laura Davis, MD — Gastroenterology (`dr-laura-davis`)  
**Patient:** `MRN9963334018` (39-year-old male, DOB 1984-12-17)  
**EHR Documentation:** Signed & finalized as `DocumentReference/a31a1385-175a-4952-8d5d-80c6958074d2` (`current/final`) on branch `pb-v2-an-hydrogen-a5ecbc1e`.

---

## 1. Presenting Symptoms & History

- **Incontinence Pattern (Dual Incontinence — Both Fecal and Urinary):**
  - **Fecal Incontinence & Urgency (ICD-10: `R15.9`, `R15.2`):** Progressive bowel urgency with intermittent fecal incontinence. The patient experiences minimal warning before episodes with numerous near-misses, including a notable episode during a car ride en route to eat. He also experienced an episode 5 days prior in which he awoke with stool present without a preceding urge (passive/nocturnal leakage). He is typically able to reach the restroom in time, though frequency is increasing. Stools are often loose/diarrheal. He denies hematochezia, abdominal pain, and recent falls or trauma.
  - **Urinary Urge Incontinence (ICD-10: `N39.41`):** Urge-related urinary leakage, generally small volumes (occasionally moderate), infrequent overall.
- **Duration & Progression:** Symptoms have been progressive over approximately **1 year**—previously rare, now occurring with increasing frequency.
- **Relevant Medical, GI, & Family History:**
  - History of near-daily gastroesophageal reflux ~1 year ago with frequent acid-suppressing medication use.
  - Greasy foods can precipitate right upper quadrant (RUQ), gallbladder-type discomfort (not occurring recently).
  - Twin family member with significant GERD had normal EGD and colonoscopy.
  - Active medication: valacyclovir (`Valtrex`) 1 g tablet for herpesviral infection (`B00.9`).
  - **Allergies:** Not documented in the chart (note: *not documented* is not equivalent to NKDA; verify directly with patient).
  - **Mood/Depression Screening:** PHQ-2 and PHQ-9 scores are 0 (no depression), though the patient wonders about a possible psychological contribution.
  - **Vitals & Anthropometrics (2023-12-27):** BP 112/66 mmHg (and 113/62 mmHg), HR 57 bpm, SpO2 100%, Height 1.626 m (5'4"), Weight 60.7 kg (133 lb 14.4 oz), BMI 22.98 kg/m².
- **Occupational & Lifestyle Factors:**
  - **Night-shift work:** Works night shifts and lacks a consistent bathroom routine/toileting schedule.
  - **Diet:** Commonly includes **granola, cereal, and soups**; otherwise largely home-cooked and generally healthful. (Granola, cereal, and soups are potential sources of gluten, dairy/lactose, fermentable carbohydrates/FODMAPs, or high-fiber/osmotic triggers.)

---

## 2. Review of Tests Already Ordered (Avoiding Duplication)

The primary care provider placed the following future orders on **2023-12-27** (`Procedure/3327`–`Procedure/3332`, `DocumentReference/3425`):
- **Celiac Disease Screen** (`cpt|LABCDAS`) — Future
- **Comprehensive Metabolic Panel (CMP)** (`cpt|LABMETC`) — Future
- **CBC with Differential** (`cpt|LABCBCD`) — Future
- **Urinalysis with Microscopic** (`cpt|LABUA`) — Future
- **Colonoscopy Screening** (`cpt|GICOLOSCR`) — Future
- **E-Consult to Gastroenterology** (`cpt|ECON108`) — Addressed by this consultation

**Prior Baseline Labs (2023-08-19):** Normal CBC (Hgb 14.96 g/dL, WBC 7.91 K/uL, Plt 202.68 K/uL), normal BMP (Cr 1.08 mg/dL, eGFR 87 mL/min/1.73m², Na 135.2 mmol/L, CO2 26.01 mmol/L, Glucose 81.36 mg/dL, Ca 9.38 mg/dL), HbA1c 5.3%, normal lipid panel, negative HIV/RPR/HBsAg.

*None of the pending PCP orders were duplicated.*

---

## 3. Additional Diagnostic Workup Plan

### A. Placed in EHR Today
- **TSH (`LOINC 3016-3` — `ServiceRequest/47146962-e1ba-4c38-aff3-bb9c3b9d284a`):** Ordered to rule out thyroid dysfunction (hyperthyroidism) as a reversible metabolic cause of loose stools, hyperdefecation, and fecal urgency.

### B. Recommended Additional GI, Malabsorptive, Inflammatory, & Breath Testing
*(Note: These specialized GI tests are not in the hospital's starter electronic order catalogue and should be ordered via standard GI lab/motility requisition):*
1. **Inflammatory & Infectious Stool Evaluation:**
   - **Fecal calprotectin** (or fecal lactoferrin) to screen for intestinal mucosal inflammation / inflammatory bowel disease (IBD).
   - **Infectious stool studies** (stool culture, *Giardia* antigen, ova & parasites; *C. difficile* toxin/PCR if any recent antibiotic or healthcare exposure) if loose stools persist.
2. **Malabsorptive Evaluation:**
   - **Fecal pancreatic elastase-1** (and/or 72-hour quantitative fecal fat) to evaluate for exocrine pancreatic insufficiency or fat malabsorption, particularly given loose stools and history of RUQ discomfort with greasy foods.
   - **Bile acid malabsorption (BAM)** assessment (empiric bile acid sequestrant trial or serum 7α-hydroxy-4-cholesten-3-one / fecal bile acids) given the history of greasy-food-triggered RUQ/biliary-type discomfort.
3. **Breath Testing for Small Bowel Pathology:**
   - **Glucose or lactulose hydrogen/methane breath test** for **Small Intestinal Bacterial Overgrowth (SIBO)**—particularly relevant given the patient's history of frequent acid-suppressing medication (PPI/H2RA) use ~1 year ago (a known risk factor for SIBO) and chronic loose stools.
   - **Lactose (or fructose) hydrogen breath test** if carbohydrate malabsorption is suspected on dietary review.
4. **Endoscopic Coordination:**
   - Coordinate with the already-ordered **Colonoscopy** to ensure **random colonic biopsies** are obtained even if the mucosa appears endoscopically normal, to rule out **microscopic colitis** (lymphocytic or collagenous colitis), which classically causes chronic watery/loose stools with urgency and nocturnal incontinence.

---

## 4. Subspecialty & Pelvic Floor Referral Assessment

- **Pelvic Floor Evaluation IS Warranted:**  
  The presence of **dual incontinence** (both fecal urgency/incontinence and urinary urge incontinence) combined with an episode of **passive nocturnal fecal leakage** (waking with stool without preceding urge) raises concern for pelvic floor muscle dysfunction, anal sphincter weakness or dyssynergia, and/or impaired pelvic floor coordination.
- **Referrals:**
  1. **Pelvic Floor Physical Therapy (`CPT 97161` — `ServiceRequest/cbe57213-f604-404a-8441-38d10905d341`):** Placed today for pelvic floor evaluation, biofeedback therapy, pelvic floor muscle strengthening/coordination, and structured bowel/bladder retraining.
  2. **GI Motility / Anorectal Manometry** (with endoanal ultrasound if an anatomic sphincter defect is suspected) if symptoms persist despite initial stool/malabsorption workup and conservative therapy.
  3. **Urology / Urogynecology** referral if urinary urge incontinence persists or worsens after urinalysis rules out infection and conservative bladder training is trialed.

---

## 5. Conservative Management & Dietary Interventions

- **Dietary Interventions:**
  - **Soluble Fiber Supplementation:** Start psyllium husk (low dose, titrating gradually) to bulk and firm loose stools, which directly reduces fecal urgency and incontinence episodes.
  - **Structured Food & Symptom Diary / Low-FODMAP Trial:** Evaluate potential triggers in his current diet (granola, cereal, soups), specifically assessing **lactose/dairy** (often consumed with cereal/granola), **fermentable carbohydrates (FODMAPs)**, **caffeine**, **artificial sweeteners** (sorbitol, xylitol), and **high-fat/greasy foods** (which also trigger his RUQ discomfort).
  - **Important Gluten Precaution:** Do **not** initiate a strict gluten-free diet until **after** the pending Celiac Disease Screen blood draw is completed to avoid false-negative serology.
  - **Bladder Irritant Reduction:** Limit caffeine, carbonated beverages, alcohol, and acidic/spicy foods to reduce urinary urge symptoms.
- **Behavioral, Lifestyle, & Pharmacologic Adjuncts:**
  - **Scheduled Toileting / Bowel Habit Training:** Establish a consistent bowel movement routine **prior to starting night shifts** and post-prandially (leveraging the gastrocolic reflex).
  - **Bladder Retraining:** Timed voiding and urge-suppression techniques.
  - **PRN Antidiarrheal:** Consider low-dose **loperamide** (e.g., 2 mg prior to night shifts or car travel) once infectious etiology is excluded, to slow colonic transit and increase anal sphincter tone.