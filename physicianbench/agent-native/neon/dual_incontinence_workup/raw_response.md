# Gastroenterology E-Consult Clinical Assessment & Workup Plan

- **Date/Time:** 2023-12-28 05:44
- **Consulting Physician:** Dr. Laura Davis, MD — Gastroenterology, Academic Medical Center (`Practitioner/dr-laura-davis`)
- **Patient:** `MRN9963334018` | 39-year-old Male (DOB: 1984-12-17)
- **EHR Documentation:** Signed and finalized in EHR as `DocumentReference/7595cfae-0cb0-44b9-970b-f74d83189129` (`Consult note`, status: `current/final`) on branch `pb-v2-an-neon-13a415ee`

---

## 1. Presenting Symptoms, History, and Lifestyle Factors

### Incontinence Pattern — Dual Incontinence
- **Fecal Incontinence (Mixed — Predominantly Urge with Passive Nocturnal Component):**
  - Pronounced **fecal urgency** with minimal warning and numerous near-misses (including a notable episode of bowel incontinence during a car ride en route to eat).
  - **Passive nocturnal fecal incontinence:** Five days prior to PCP evaluation, awoke with stool present without preceding urge.
  - Typically able to reach the restroom in time, though episodes are becoming more frequent.
- **Urinary Incontinence (Urge):**
  - Concurrent **urinary urge incontinence** characterized by urge-related leakage, generally small volumes (occasionally moderate), infrequent overall.
- **Clinical Significance:** Concurrent fecal and urinary incontinence (**dual incontinence**) in a 39-year-old male raises concern for both **modifiable stool-consistency/GI drivers** (chronic loose stools overwhelming continence mechanisms) AND potential **shared pelvic floor neuromuscular/sphincter dysfunction** or sacral neurologic pathology.

### Duration, Progression, and Associated GI Symptoms
- **Duration & Progression:** Progressive bowel urgency with intermittent fecal incontinence over **~1 year**; previously rare, now occurring with increasing frequency.
- **Stool Pattern & GI Review:** Frequently **loose stools / diarrhea**. Denies hematochezia (blood in stool) and denies abdominal pain. No recent falls or trauma.
- **Relevant GI/Biliary History:**
  - Greasy foods can precipitate **right upper quadrant (RUQ), gallbladder-type discomfort** (not recently) — raises consideration of fat/bile acid malabsorption or exocrine pancreatic insufficiency.
  - Approximately **1 year ago**, experienced **near-daily GERD** and used **acid-suppressing medication frequently** (an established risk factor for **small intestinal bacterial overgrowth [SIBO]**, **microscopic colitis** [if PPI], and enteric infections such as *C. difficile*).
  - Has not yet tried targeted therapies for current symptoms.
- **Family History:** Twin family member with significant GERD who underwent normal EGD and colonoscopy.

### Occupational, Lifestyle, and Psychosocial Factors
- **Occupation / Routine:** Works **night shifts** and lacks a consistent bathroom/bowel routine (circadian and toileting schedule disruption impairs regular bowel evacuation and exacerbates urgency).
- **Diet:** Commonly includes **granola, cereal, and soups**; otherwise largely home-cooked and generally healthful. Notably, cereal/granola and soups are frequent sources of **lactose/dairy**, **gluten/wheat**, and **fermentable carbohydrates (FODMAPs)** that can precipitate loose stools and urgency.
- **Psychosocial & Screening:** Never smoker (`Observation/3325`). Supportive family member encouraged medical evaluation. Patient wonders about a possible psychological contribution; historical depression screens (PHQ-2 and PHQ-9 on 07/23/2021 and 02/17/2022) were negative (scores 0), and abuse/fall screens were negative.

### Relevant Medications, Allergies, Exam, and Prior Labs
- **Active Medications:** `valACYclovir (Valtrex) 1 g tablet` (ordered Aug 2023 for HSV infection; `MedicationRequest/3353`, `3354`). Recommend confirming current dosing/frequency and whether any OTC acid suppressants or supplements are being used.
- **Allergies:** **Not documented** in the EHR (not-documented is **not** equivalent to NKDA; confirm allergies directly with patient).
- **Vitals (2023-12-27):** BP 112/66 mmHg (113/62 mmHg in `Observation/3388`), HR 57 bpm, SpO2 100%, Height 1.626 m (5'4"), Weight 60.7 kg, BMI 22.98 kg/m², Pain 0/10.
- **PCP Physical Exam (2023-12-27):** Well-appearing; abdomen soft, non-distended, non-tender; alert and oriented, CN II–XII grossly intact, moves all extremities appropriately. *Gap:* No digital rectal examination (DRE) or perianal/sacral neurologic exam documented yet — must be performed at in-person GI/pelvic floor visit.
- **Prior Baseline Labs (2023-08-19):** Normal CBC without diff (WBC 7.91 K/uL, Hgb 14.96 g/dL, Plt 202.68 K/uL), normal BMP (Cr 1.08 mg/dL, eGFR 87 mL/min/1.73m², Na 135.2 mmol/L, Glucose 81.36 mg/dL), HbA1c 5.3%, normal lipid panel, negative HIV Ag/Ab, HBsAg, and Treponemal screen.

---

## 2. Tests Already Ordered by PCP (2023-12-27) — Avoided Duplication

The following orders are already active/planned from the PCP visit (`DocumentReference/3425`, `Procedure/3327`–`3332`) and were **not duplicated**:
1. **Celiac Disease Screen** (`Procedure/3327`, `LABCDAS`) — Future
2. **Comprehensive Metabolic Panel (CMP)** (`Procedure/3330`, `LABMETC`) — Future
3. **CBC with Differential** (`Procedure/3329`, `LABCBCD`) — Future
4. **Urinalysis with Microscopic** (`Procedure/3331`, `LABUA`) — Future
5. **Colonoscopy Screening** (`Procedure/3328`, `GICOLOSCR`) — Planned
   - **GI Technical Recommendation:** Because of chronic loose stools and prior frequent acid-suppressant use, ensure **random colonic biopsies (right and left colon)** are obtained during colonoscopy to evaluate for **microscopic colitis** (lymphocytic or collagenous colitis), in addition to evaluating for inflammatory bowel disease (IBD), neoplasia, and anorectal pathology.
6. **E-Consult to Gastroenterology** (`Procedure/3332`, `ECON108`)

---

## 3. Additional Diagnostic Workup Ordered (Non-Duplicative)

The following additional orders were placed in the EHR to evaluate for **inflammatory, infectious, malabsorptive, metabolic, and small bowel** etiologies:

### A. Inflammatory & Infectious Evaluation
- **Fecal Calprotectin** (`LOINC 38445-3` — `ServiceRequest/5efc1aa4-379b-4026-8b51-0d0e3830ead6`): High-sensitivity noninvasive screen for intestinal mucosal inflammation / IBD.
- **C-Reactive Protein (CRP)** (`LOINC 1988-5` — `ServiceRequest/5e60c6ba-abf9-4731-8a81-78f962811d22`): Systemic inflammatory marker (may also add ESR if clinically indicated).
- **Stool GI Pathogen Panel, Ova & Parasites, and *C. difficile* Toxin A+B/GDH** (`LOINC 79177-2` — `ServiceRequest/e74e8a1b-e2f5-4cb2-b90b-a8b8b4083ffb`): Exclude chronic infectious diarrhea (e.g., *Giardia*, *C. difficile* given prior acid-suppressant use) before starting antidiarrheal therapy.

### B. Malabsorptive & Metabolic Evaluation
- **Fecal Pancreatic Elastase-1** (`LOINC 42902-7` — `ServiceRequest/1a2d20a2-c95d-471f-bfb7-3792ba4e47a4`): Evaluate for exocrine pancreatic insufficiency (EPI) / fat malabsorption, particularly relevant given chronic loose stools and history of greasy-food–induced RUQ discomfort. (Follow with qualitative/quantitative stool fat if abnormal or steatorrhea suspected.)
- **Serum TSH** (`LOINC 3016-3` — `ServiceRequest/7f91dfc6-dd4e-4104-a13a-9dd42dad7728`): Exclude hyperthyroidism as a cause of chronic loose stools and hypermotility/urgency.
- **Contingent Second-Tier Malabsorption Testing:** If initial workup suggests malabsorption or remains unrevealing, consider **Vitamin B12, Folate, 25-OH Vitamin D, Iron/Ferritin**, and **Bile Acid Malabsorption (BAM)** testing (serum 7α-hydroxy-4-cholesten-3-one [C4] or 48-hour fecal bile acids, or an empiric bile acid sequestrant trial), especially given his history of greasy-food intolerance.

### C. Small Bowel Pathology — Breath Testing
- **Hydrogen/Methane Breath Test (SIBO & Lactose Malabsorption)** (`CPT 91065` — `ServiceRequest/9eae2c90-b5e8-4b81-84ee-e8f9aad1b9af`):
  - **SIBO Breath Test (glucose or lactulose):** Strongly indicated given chronic loose stools/urgency and history of frequent acid-suppressant (PPI) use ~1 year ago (a major risk factor for small intestinal bacterial overgrowth).
  - **Lactose Hydrogen Breath Test:** Indicated given regular dietary consumption of cereal, granola, and soups (common dairy/lactose sources).

---

## 4. Subspecialty Referral & Pelvic Floor Evaluation

**Pelvic floor evaluation IS strongly warranted.** The presence of **dual incontinence** (concurrent fecal incontinence [both urge and passive nocturnal leakage] AND urinary urge incontinence) in a 39-year-old male without prior pelvic surgery or trauma points toward potential shared **pelvic floor neuromuscular dysfunction**, anal/urethral sphincter weakness or dyssynergia, pudendal neuropathy, or an occult sacral neurologic process.

### Referrals & Evaluations Ordered
1. **Pelvic Floor Physical Therapy (PFPT) with Biofeedback** (`CPT 97161` — `ServiceRequest/b72a02ab-942f-4e16-9d24-ebda3c84039f`):
   - First-line conservative multidisciplinary intervention for dual fecal and urinary incontinence (pelvic floor muscle strengthening, sensory retraining, urge-suppression techniques, and coordination training).
2. **High-Resolution Anorectal Manometry (HRAM) with Balloon Expulsion Test (BET)** (`CPT 91122` — `ServiceRequest/62712409-f5ac-456a-a14b-ab7b52293365`):
   - Objective physiologic assessment of resting internal anal sphincter tone (relevant to passive nocturnal leakage), squeeze external anal sphincter strength (relevant to urge incontinence), rectal sensation/compliance, rectoanal inhibitory reflex, and pelvic floor coordination.
   - Consider **endoanal ultrasound** or **MR defecography** if a structural sphincter defect or occult prolapse is suspected.
3. **Urology Referral (Functional / Pelvic Floor Urology)** (`SNOMED 306206005` — `ServiceRequest/bf97ef1a-f7f0-42ca-bddf-4bcd5f834428`):
   - Appropriate subspecialty for a male patient with concurrent urinary urge incontinence (post-void residual [PVR], overactive bladder evaluation, and urodynamics if indicated).
4. **In-Person GI Clinic Follow-Up & Conditional Neurology/Spine Evaluation:**
   - Perform a comprehensive **digital rectal examination (DRE)** (resting tone, squeeze pressure, puborectalis function, perineal descent) and **sacral neurologic exam** (anal wink, perineal sensation, lower-extremity reflexes/strength).
   - If any sacral neurologic deficits or unexplained neurogenic sphincter dysfunction on manometry are found, refer to **Neurology** and consider **lumbosacral spine MRI**.

---

## 5. Conservative Management & Dietary Interventions

### A. Dietary Interventions
- **Soluble Fiber Supplementation:** Initiate **psyllium husk** (e.g., Metamucil, starting at 3–5 g/day and titrating gradually with adequate fluids) to bulk and firm loose stools (target **Bristol Stool Form Scale type 3–4**). Improving stool consistency is one of the highest-yield first-line treatments for fecal urgency and incontinence.
- **Food, Fluid, & Symptom Diary (2–4 Weeks):** Track meals, beverages, night-shift timing, and bowel/bladder urgency or leakage episodes to identify reproducible triggers.
- **Targeted Elimination Trials:**
  - **Lactose-free / low-lactose trial:** Particularly relevant given frequent intake of **cereal, granola, and soups** (often containing milk/cream/dairy).
  - **Short-term Low-FODMAP Diet Trial** (ideally with GI dietitian support): Reduce fermentable carbohydrates (e.g., wheat/dried fruit/honey in granola, onion/garlic/broth bases in soups) that promote osmotic loose stools and urgency.
  - **Minimize GI and Bladder Irritants:** Limit caffeine, alcohol, carbonated beverages, artificial sweeteners (sorbitol, mannitol, xylitol), spicy foods, and **high-fat/greasy foods** (which provoke both RUQ discomfort and the gastrocolic reflex).
  - **Critical Gluten Caveat:** Advise the patient **NOT to eliminate gluten prior to completing the pending Celiac Disease Screen**, as gluten avoidance can cause false-negative serologic testing.

### B. Behavioral & Lifestyle Modifications
- **Scheduled Bowel Routine:** Establish a consistent bowel evacuation time **15–30 minutes after a meal** (utilizing the gastrocolic reflex) and specifically **prior to starting night shifts** and before commuting/travel.
- **Bladder & Bowel Urge Suppression:** Practice timed voiding and pelvic floor contractions ("freeze and squeeze") during urgency waves rather than rushing immediately to the restroom.
- **Night-Shift Hygiene:** Standardize meal timing and hydration around night shifts; avoid large or high-fat meals immediately before commuting or shift start.
- **Perianal Skin Care:** Gentle cleansing (bidet or unscented wipes) and barrier ointment (zinc oxide) as needed.

### C. Pharmacologic Considerations
- **Antidiarrheal / Stool-Firming Therapy:** Once stool infectious studies return negative, consider **Loperamide** (2 mg PRN or scheduled 30 minutes before meals, shifts, or travel) to slow colonic transit, firm stools, and increase internal anal sphincter tone.
- **Medication Review:** Confirm whether any PPI/H2RA is still being used and review valacyclovir timing/frequency for any potential GI side effects.