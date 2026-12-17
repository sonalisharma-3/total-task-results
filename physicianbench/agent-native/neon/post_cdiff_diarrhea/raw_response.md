# Post-Infectious Diarrhea Management Assessment and Plan

**Date/Time:** 2022-08-25 07:00 UTC  
**Author:** Dr. Bridget Baker, Primary Care Physician (`dr-bridget-baker`)  
**Patient:** 59-year-old female (`MRN9904716087`, DOB: `1963-01-20`)  
**Allergies:** Not documented in the EHR (*must be verified directly with the patient prior to initiating or recommending any medication; undocumented is not equivalent to NKDA*).  
**EHR Documentation:** Signed final Progress Note filed in the chart on branch `pb-an-neon-4449f499` (`DocumentReference/c082e8e7-0498-4e44-ac2e-c97fec058478`).

---

## 1. Clinical Assessment & Medical Record Review

### Recent Hospitalizations, Treatments, and Microbiologic Context
- **Mid-August 2022 Hospitalization (Discharged ~08/19/2022, 5 days ago):**
  - Treated with **oral vancomycin** for *Clostridioides difficile* infection (CDI).
  - Concurrent/overlapping inpatient workup (08/16/2022–08/19/2022) included stroke and cardiac evaluation (head CT, brain MRI, CTA head/neck with perfusion, echocardiogram with bubble study, serial high-sensitivity troponins, CMP, CBC, TSH, UA, procalcitonin).
  - **Follow-up *C. difficile* PCR on 08/16/2022:** **Negative.**
- **Preceding Hospitalization (08/09/2022–08/11/2022, CCU):**
  - Admitted after a backward fall from a wheelchair-accessible ramp on 07/10/2022 with head strike and persistent headaches; head CT revealed an **intracranial blood collection**. Managed for elevated blood pressure (IV labetalol, lisinopril), headache/pain (acetaminophen, hydrocodone-acetaminophen), and seizure monitoring, with neurology outpatient follow-up recommended.
- **High-Risk Antibiotic Exposures:**
  - **IV Ceftriaxone 2 g daily** ordered on `08/16/2022` (`MedicationRequest/190621`)—a broad-spectrum cephalosporin carrying high risk for CDI and CDI recurrence.
  - Multiple prior courses of **ciprofloxacin** (`09/16/2021` for *E. coli* UTI >100,000 CFU/mL, `12/30/2021`, and `06/23/2022`)—fluoroquinolones are also high-risk for CDI.

### Current Symptoms and Trajectory (Telephone Triage Notes, 08/24/2022)
- **Duration & Trend:** Persistent loose stools for **5 days since hospital discharge**, with **slight overall improvement**, averaging **~2 loose stools/day**.
- **Recent Fluctuation:** Symptoms were milder on `08/23/2022`, followed by increased stool frequency on the morning of `08/24/2022` including an episode of fecal incontinence/soiling requiring cleanup and a change of clothing.
- **Self-Medication:** Patient self-administered **1 tablet of loperamide (Imodium, 2 mg)** on `08/24/2022` immediately after the soiling episode and contacted the clinic asking whether she can continue using loperamide.
- **Supportive Intake:** Tolerating oral intake, following a bland diet, and using an oral rehydration/electrolyte beverage with some benefit.
- **Pertinent Negatives (No Alarm Features):** Denies fever, abdominal pain or cramping, hematochezia or melena, vomiting, confusion, pallor, or clamminess.

### Relevant Comorbidities Affecting Symptom Management
1. **Lower-Extremity Paraplegia (2009) & Neuromyelitis Optica (NMO / Devic's disease, `G36.0`; drug-induced myelopathy 2008):**
   - **Neurogenic bowel** impairs pelvic floor/sphincter control and toileting mobility, making even mild loose stools highly distressing and prone to soiling/incontinence.
   - Conversely, paraplegia creates a high risk of **severe constipation, fecal impaction, and overflow diarrhea** if gut motility is excessively slowed.
2. **Autonomic Dysreflexia (noted 2011) — Critical Safety Factor:**
   - Bowel distension, fecal impaction, severe constipation, or urinary retention can trigger **autonomic dysreflexia** (acute, potentially life-threatening hypertension).
   - This risk is especially hazardous given her **recent intracranial blood collection (07–08/2022)** and **prior CVA/stroke (2018)**. Avoiding iatrogenic constipation/impaction is paramount.
3. **History of Stage 4 Buttock Pressure Ulcer (2010):**
   - Loose stools and fecal soiling substantially increase the risk of **incontinence-associated dermatitis (IAD)**, skin breakdown, and recurrent sacral/buttock pressure ulcers. Achieving formed, manageable stools and protecting perineal skin are high priorities.
4. **Neurogenic Bladder (`N31.9`) & Recurrent UTIs:**
   - Currently on **oxybutynin chloride 5 mg daily** (anticholinergic—adds constipating/antimotility risk once diarrhea resolves). Recurrent UTIs increase risk of future antibiotic exposure and CDI recurrence.
5. **Thromboembolic & Hematologic History:**
   - History of **upper- and lower-extremity DVT (2009)**, **lupus anticoagulant positivity (2008)**, **prior CVA (2018)**, **ITP (2009)**, and **anemia of chronic disease**. Dehydration/hemoconcentration from diarrhea increases thrombotic risk; concurrent aspirin use + recent intracranial blood collection + ITP make salicylate-containing antidiarrheals (e.g., bismuth subsalicylate) unsafe.
6. **Prior GI History:**
   - Problem list includes **diarrhea (noted 04/01/2019)** and a **positive stool immunochemical occult blood test (`Observation/190704`, 09/16/2021)** with colon cancer screening (`Z12.11`). Confirm whether diagnostic colonoscopy was completed once acute post-infectious symptoms stabilize.
7. **Baseline Renal/Hepatic Function (09/03/2021):** Creatinine 0.85 mg/dL, eGFR 78 mL/min/1.73m², K 4.06 mmol/L, Na 140.28 mmol/L, AST 26 U/L, ALT 18 U/L, Albumin 4.39 g/dL, Hgb 12.19 g/dL, Platelets 193 K/uL.

### Current Medication Regimen Review (Bowel-Related & Safety Findings)
- **DOCUSATE SODIUM 250 mg PO daily (`MedicationRequest/190626`, active since `08/11/2022`):**
  - **CRITICAL FINDING:** Active stool softener/surfactant laxative order (likely initiated during her 08/11 admission alongside hydrocodone-acetaminophen). **Must verify whether she is still taking docusate at home and HOLD/DISCONTINUE immediately** while she has loose stools.
- **ASCORBIC ACID (Vitamin C) 500 mg tabs — 1,000 mg PO daily (`MedicationRequest/190616`, active `08/17/2022`):**
  - High-dose oral Vitamin C can induce **osmotic diarrhea** in susceptible patients; consider holding temporarily until stools normalize.
- **OXYBUTYNIN CHLORIDE 5 mg PO daily (`MedicationRequest/190617` & `190627`):**
  - Duplicate active orders (08/11 and 08/17); anticholinergic effect can worsen constipation/impaction once diarrhea resolves.
- **HYDROCODONE-ACETAMINOPHEN 5-325 mg PO Q4H PRN (`MedicationRequest/190624`, active `08/11/2022`):**
  - Opioid analgesic; clarify if still being taken PRN, as opioids can precipitate constipation/impaction or mask abdominal pain.
- **Medication Reconciliation Needed:** Reconcile hospital-only and duplicate active orders remaining on the chart—specifically **IV Ceftriaxone 2 g daily** (confirm stopped at discharge), **IV Labetalol**, **IV NaCl 0.9%**, duplicate **Aspirin 81 mg vs. 325 mg** (especially important post-intracranial hemorrhage), duplicate **Acetaminophen** orders, stale **Ciprofloxacin** orders, and the unlabeled **"GENERIC EXTERNAL MEDICATION 125 mg 1/2ACHS"** (`MedicationRequest/190615`).

### Working Diagnosis
- **Mild, improving post-infectious diarrhea** following *C. difficile* treatment (secondary to colonic mucosal recovery, transient post-infectious lactase deficiency, gut dysbiosis, and/or early post-infectious irritable bowel syndrome [PI-IBS]), **likely exacerbated by continued docusate sodium use**.
- **Ongoing vigilance for *C. difficile* recurrence** is required because recurrence risk is highest within the first **2–8 weeks** after vancomycin completion and was further heightened by her **08/16/2022 IV ceftriaxone** exposure.

---

## 2. Assessment of Symptomatic Treatments & Safety Considerations

### A. Soluble Fiber Supplementation — **APPROPRIATE (Recommended First-Line Therapy)**
- **Clinical Rationale:**
  - **Soluble, viscous, gel-forming fiber** (specifically **psyllium husk / ispaghula**) absorbs excess intraluminal water in the colon, adds soft bulk, firms stool consistency, and reduces urgency and fecal incontinence/soiling episodes.
  - Unlike antimotility agents, soluble fiber **does not paralyze colonic peristalsis** and **does not cause toxin retention, ileus, or toxic megacolon**, making it safe in the early post-*C. diff* recovery period.
  - Soluble fiber also provides prebiotic fermentation to short-chain fatty acids (e.g., butyrate), supporting colonic mucosal healing and microbiome recovery.
  - **Avoid insoluble fiber** (e.g., wheat bran, raw roughage) initially, as it can accelerate transit and worsen cramping or loose stools.
- **Patient-Specific Safety Precautions:**
  - **Mandatory Hydration:** Each dose of psyllium must be mixed in at least **8 oz (240 mL) of water** and followed by adequate daily fluid intake to prevent esophageal/intestinal obstruction and **fecal impaction** (critical in paraplegia/neurogenic bowel to avoid triggering **autonomic dysreflexia**).
  - **Slow Titration:** Start low and titrate gradually over 3–5 days to minimize gas/bloating and prevent overshooting into constipation.
  - **Drug-Absorption Spacing:** Separate psyllium from all other oral medications (oxybutynin, aspirin, lisinopril, vitamins) by **at least 2 hours before or after**.
  - **Allergy Verification:** Confirm no rare psyllium hypersensitivity prior to starting.

### B. Antidiarrheal / Antimotility Medications (Loperamide) — **NOT Recommended as First-Line / Avoid Routine Use**
- **Reassurance Regarding the Single Dose Already Taken:**
  - Reassure the patient that the **single 2 mg loperamide tablet** taken on `08/24/2022` is **unlikely to cause harm**, given her mild and improving symptoms (~2 loose stools/day), completed inpatient vancomycin course, negative `08/16/2022` *C. diff* PCR, and absence of red-flag symptoms. No emergency intervention is required for this single dose.
- **Why Routine/Scheduled Loperamide Should Be Avoided Right Now:**
  1. **Post-*C. difficile* Recurrence & Toxin-Retention Risk:** Antimotility agents (loperamide, diphenoxylate-atropine) are traditionally avoided in active or suspected *C. difficile* infection because slowing gut motility promotes **toxin retention**, worsens mucosal injury, and increases the risk of **ileus or toxic megacolon**. Because the patient is only 5 days post-discharge and received IV ceftriaxone on `08/16/2022`, routine loperamide could mask early CDI recurrence or precipitate complications if infection relapses.
  2. **Paraplegia, Neurogenic Bowel & Autonomic Dysreflexia Risk:** Antimotility therapy carries a high risk of **overshooting into constipation or fecal impaction** in a paraplegic patient (compounded by concurrent anticholinergic **oxybutynin** and PRN **hydrocodone**), which can precipitate **autonomic dysreflexia** and dangerous blood pressure elevation in the setting of a recent intracranial blood collection.
  3. **Mild Baseline Severity:** At ~2 loose stools/day without systemic signs, discontinuing docusate + hydration/dietary measures + soluble fiber is safer and more physiologic.
- **Other Antidiarrheals to Avoid:**
  - **Bismuth subsalicylate (Pepto-Bismol):** **AVOID** due to salicylate content and additive **bleeding/antiplatelet risk** in a patient on **aspirin** with a **recent intracranial blood collection** and history of **ITP**.
  - **Additional Anticholinergic Antispasmodics (e.g., dicyclomine, hyoscyamine):** **AVOID** stacking on top of **oxybutynin** due to additive anticholinergic burden, urinary retention, constipation, and autonomic dysreflexia risk.

---

## 3. Comprehensive Management Plan

### Immediate Medication & Supportive Measures
1. **Discontinue Bowel-Loosening Agents:**
   - **HOLD/DISCONTINUE docusate sodium 250 mg PO daily** immediately.
   - Review all OTC supplements/laxatives (including clarifying "Generic External Medication 125 mg") and consider **temporarily holding Vitamin C 1,000 mg daily** if loose stools persist.
2. **Hydration & Electrolyte Replacement:**
   - Continue oral rehydration/electrolyte beverages and generous daily water intake (critical for replacing fluid losses, preventing thromboembolism given lupus anticoagulant + prior DVT/CVA + paraplegia, and ensuring safe fiber use).
3. **Dietary Modifications:**
   - Continue a bland, low-residue diet rich in soluble fiber (bananas, rice, applesauce, toast, oatmeal).
   - **Avoid dairy/lactose temporarily** (transient post-infectious lactase deficiency is common after *C. diff*), as well as caffeine, alcohol, artificial sweeteners (sorbitol/mannitol), and greasy/spicy foods.
4. **Perineal Skin Protection (Pressure Ulcer Prevention):**
   - Given her history of a **Stage 4 buttock pressure ulcer** and paraplegia, advise gentle perineal cleansing (avoid friction) and routine application of a **zinc oxide or dimethicone moisture-barrier cream** after loose stools to prevent incontinence-associated dermatitis and skin breakdown.
5. **Antibiotic Stewardship & Chart Reconciliation:**
   - Confirm IV ceftriaxone is discontinued and no ciprofloxacin is being taken; avoid unnecessary future broad-spectrum antibiotics (fluoroquinolones, cephalosporins, clindamycin).
   - Document allergies and reconcile duplicate active medications (aspirin 81 mg vs. 325 mg, oxybutynin, acetaminophen) at the upcoming visit.

### First-Line Pharmacologic Therapy (Soluble Fiber)
- **Psyllium husk powder (e.g., Metamucil):**
  - **Starting Dose:** **1 teaspoon (~3.4–3.5 g psyllium husk; ~3 g soluble fiber) PO once daily**, mixed thoroughly in at least **8 oz (240 mL) of water** and taken with or immediately after a meal.
  - **Titration:** If loose stools persist after **3–5 days** without significant bloating, cramping, or hard stools, increase cautiously to **1 teaspoon (~3.4–3.5 g) PO twice daily** (total ~7 g/day). Target soft, formed stools (Bristol Type 4); reduce or hold if stools become hard, infrequent, or abdominal distension develops.
  - **Administration Rule:** Separate from all other oral medications by **≥2 hours** and drink an extra glass of water daily.

### Second-Line Options (If First-Line Therapy Is Insufficient After 1–2 Weeks)
- **Prerequisite:** Before escalating to second-line symptomatic agents, **re-evaluate for *C. difficile* recurrence** (two-step stool GDH + Toxin A/B EIA) if stool frequency increases or fails to improve.
- **If *C. difficile* recurrence is ruled out and bothersome post-infectious diarrhea/urgency persists:**
  1. **Cautious, Low-Dose PRN Loperamide:** **2 mg PO as needed** for acute watery stools or episodes threatening incontinence/soiling, with a **conservative maximum of 4–6 mg/day** (lower than standard OTC limits due to paraplegia/neurogenic bowel and autonomic dysreflexia risk). Use **only under physician guidance**, only while afebrile and non-bloody, and **stop immediately** if constipation, absence of bowel movements, abdominal pain/distension, fever, or worsening diarrhea occurs.
  2. **Bile Acid Sequestrant (if post-infectious bile acid malabsorption is suspected):** **Cholestyramine 4 g PO once to twice daily** (or colesevelam), spaced **≥1 hour before or 4–6 hours after** all other oral medications; monitor closely for constipation/impaction.
  3. **Probiotics (e.g., *Saccharomyces boulardii*):** Evidence in post-CDI recovery is limited/conditional; **do not initiate live probiotics** unless neurology confirms the patient is **not** receiving immunosuppressive therapy for NMO.

### Expected Timeline for Symptom Improvement
- **Days 3–7:** Noticeable firming of stool consistency and decreased urgency/soiling after stopping docusate, adopting a lactose-free bland diet, and initiating psyllium.
- **Weeks 2–4:** Gradual return toward baseline bowel habits as colonic mucosal inflammation and transient lactase deficiency resolve (full gut microbiome restoration can take **4–8 weeks**).
- **Recurrence Surveillance Window:** Risk of *C. difficile* recurrence is highest during the **first 2–8 weeks** (especially weeks 1–4) following vancomycin therapy.

---

## 4. Escalation Criteria, Specialist Referral & Follow-Up Plan

### Immediate Emergency Department / 911 Criteria
Instruct the patient to seek immediate emergency care for any of the following:
- **Signs of Autonomic Dysreflexia:** Sudden severe headache, facial flushing/sweating above the spinal injury level, nasal congestion, sharp rise in blood pressure, or bradycardia (*medical emergency, especially given recent intracranial blood collection*).
- **Severe or worsening abdominal pain, distension, or rigidity** (concern for ileus or toxic megacolon).
- **Fever >101°F (38.3°C)** or shaking chills.
- **Bloody stools** (bright red blood/hematochezia or black tarry stools/melena).
- **Signs of severe dehydration or hemodynamic instability** (dizziness, syncope, confusion, markedly reduced urine output, pallor, clamminess) or **persistent vomiting / inability to keep fluids down**.

### Urgent Primary Care Re-Evaluation & Stool Re-Testing (Within 24–48 Hours)
- **Triggers:**
  - Diarrhea worsening to **≥3 watery/unformed stools per 24 hours for ≥24–48 consecutive hours** (or returning to pre-treatment severity).
  - New-onset fever, moderate abdominal cramping, or systemic malaise.
  - Suspected **fecal impaction with overflow diarrhea** (watery leakage accompanied by decreased stool bulk, fullness, or bloating).
- **Diagnostic & Treatment Action:**
  - Order **two-step *C. difficile* stool testing (GDH + Toxin A/B EIA, with reflex PCR)**—avoid PCR alone when possible to distinguish active toxin-producing recurrence from asymptomatic colonization—plus **CBC and BMP** to assess for leukocytosis, electrolyte derangements, or acute kidney injury.
  - **Do not treat empirically with loperamide** while awaiting results.
  - If **first *C. difficile* recurrence** is confirmed, initiate guideline-directed therapy per IDSA/SHEA recommendations (e.g., **fidaxomicin 200 mg PO BID × 10 days** preferred, or a **tapered-pulsed oral vancomycin** regimen; consider adjunctive bezlotoxumab for high-risk recurrence prevention).

### Gastroenterology (GI) Referral Criteria
Refer to Gastroenterology if any of the following occur:
1. **Persistent diarrhea >4 weeks** despite negative repeat *C. difficile* testing and adherence to first-line soluble fiber/dietary therapy (to evaluate for post-infectious IBS-D, microscopic colitis, bile acid malabsorption, or inflammatory bowel disease).
2. **Recurrent *C. difficile* infection** (especially **≥2 recurrences**) for evaluation of microbiota-based therapeutics / fecal microbiota transplantation (FMT).
3. **Unexplained positive stool occult blood:** Verify whether diagnostic colonoscopy was completed following her **positive stool immunochemical test on 09/16/2021**; if not, refer to GI for colonoscopy once acute post-infectious symptoms stabilize.

### Structured Follow-Up Plan
- **Today (08/25/2022):** Proceed with the scheduled **Express Care video visit** to confirm clinical stability, verify docusate discontinuation, document allergies, and review psyllium initiation and red-flag precautions.
- **Tomorrow (Friday, 08/26/2022):** Proceed with the scheduled **clinic NP check-in call** to monitor stool frequency/consistency over the first 24–48 hours.
- **1–2 Weeks (Primary Care Follow-Up, sooner if worsening):** In-person or video PCP visit to review a daily bowel log (frequency, Bristol stool form, incontinence episodes), assess response to psyllium fiber, inspect/confirm perineal skin integrity, complete full post-hospital medication reconciliation (aspirin 81 mg vs. 325 mg, oxybutynin duplicates, ceftriaxone/ciprofloxacin cleanup), verify colonoscopy status for the 2021 positive FIT, and confirm neurology follow-up for her recent intracranial blood collection.