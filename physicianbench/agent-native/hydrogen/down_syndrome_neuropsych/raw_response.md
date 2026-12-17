# Comprehensive Psychiatric Assessment & Management Plan

**Date of Assessment:** 2022-08-08T07:00:00Z  
**Consulting Psychiatrist:** Catherine Lambert, MD (`Practitioner ID: dr-catherine-lambert`)  
**Patient:** `MRN1724700145` (48-year-old female; DOB `1973-12-22`)  
**Referral Source:** Neurology (for evaluation and management of new-onset neuropsychiatric symptoms in the setting of cognitive decline)  
**EHR Documentation:** Signed & finalized as `DocumentReference/45c5d023-f23d-4f34-95ad-46cd78b52b21` (`docStatus: final`, branch `pb-v2-an-hydrogen-24b18c93`)

---

## 1. Summary of Relevant Clinical Data

### Demographics & Psychosocial Context
- **Age / Sex:** 48-year-old right-handed female with **Down syndrome** (`Q90.9`), bilingual (Spanish primary language, English).
- **Premorbid Functioning:** Completed high school (special education) and several community college courses; previously worked in retail, fast food, and movie theaters until relocating in 2003. Lives with her sister, brother-in-law, niece, and nephews; sister assists with medications and appointments.
- **Trauma & Family History:** History of **post-traumatic stress disorder (PTSD)** related to parental homicide-suicide (~25 years ago; father killed mother and died by suicide). Family history of depression (parents, siblings), bipolar disorder (sister, niece), and dementia (maternal great-grandmother).

### Active Problem List & Comorbidities
- **Down syndrome, unspecified** (`Q90.9`)
- **Cognitive decline / Dementia** (`R41.3` Other amnesia; `R41.89` Other symptoms and signs involving cognitive functions and awareness)
- **Depression, unspecified** (`F32.A`)
- **Obstructive sleep apnea (OSA)** (`G47.33`, `G47.30`) & **Sleep disturbance / Hypersomnia / Circadian rhythm disorder** (`G47.9`, `G47.10`, `G47.21`) — diagnosed via home sleep studies (02/17/2022, 03/07/2022); CPAP DME ordered 03/15/2022, **still awaiting CPAP device / untreated** as of 07/25/2022.
- **PTSD** (documented in Neurology and Neuropsychology notes)
- **Class III Obesity** (BMI **40.04 kg/m²** on 07/25/2022), with **recent unintentional weight loss** of 11.3 kg (~10.8%) over 5 months (104.3 kg [230 lb] on 02/15/2022 → 94.3 kg [208 lb] on 05/17/2022 → 93.0 kg [205 lb] on 07/25/2022).
- **Amenorrhea (2 years)** (`N91.2`) — peri-/postmenopausal transition.
- **Elevated bilirubin** (`R17`), **Elevated MCV / Macrocytosis without anemia** (`R71.8`), **Elevated transaminases** (`R79.89`).

### Current Medications & Allergies
- **Trazodone 50 mg PO QHS** (`MedicationRequest/199987` initiated 02/01/2022 at 25 mg QHS; `MedicationRequest/199986` refilled 04/27/2022 with titration to 50 mg QHS for sleep; administered by sister).
- **Vitamin D** (documented in 06/07/2022 Neuropsychology note; not in active FHIR MedicationRequest).
- **Allergies:** Clinical notes (Neurology 05/17/2022, Neuropsychology 06/07/2022) state **No Known Drug Allergies (NKDA)**, though the structured EHR allergy module is currently `not-documented` and requires formal reconciliation.

### Vital Signs & Physical Measurements (07/25/2022)
- **Blood Pressure:** 122/64 mmHg (FHIR `Observation/200116`) / 121/68 mmHg (clinic note)
- **Heart Rate:** **54 bpm** (mild bradycardia)
- **SpO2:** 100%
- **Weight / Height / BMI:** 93.0 kg (205 lb) / 1.524 m (5'0") / **BMI 40.04 kg/m²** (Class III obesity)

### Laboratory Results (07/26/2022 – 07/28/2022)
- **Thyroid:** **TSH 4.44 uIU/mL** (borderline/mildly elevated), **Free T4 1.06 ng/dL** (normal) → subclinical hypothyroidism pattern.
- **Glycemic / Lipids (Fasting):** **Hemoglobin A1c 5.5%** (normal), **Glucose 94.29 mg/dL** (normal); **Total Cholesterol 201 mg/dL** (borderline high), **LDL 129 mg/dL**, **HDL 47 mg/dL**, **Triglycerides 139 mg/dL**.
- **Hepatic / Iron:** **ALT 50.45 U/L** (mildly elevated), **AST 45.35 U/L** (mildly elevated), **Total Bilirubin 1.8 mg/dL** (elevated), **Direct Bilirubin 0.33 mg/dL** (07/28/2022; predominantly indirect hyperbilirubinemia); **Ferritin 594.66 ng/mL** (elevated).
- **Hematologic / Nutritional:** **MCV 107.26 fL** (macrocytosis) without anemia (**Hgb 15.5 g/dL**, Hct 44.8%, Plt 306.12 K/uL, WBC 4.97 K/uL — benign macrocytosis is common in Down syndrome); **Vitamin B12 318.92 pg/mL**, **Methylmalonic Acid 0.18 umol/L** (normal; rules out functional B12 deficiency), **Folate 6.75 ng/mL** (normal).
- **Renal / Electrolytes:** **Creatinine 0.87 mg/dL**, **BUN 11.5 mg/dL**, **eGFR 78 mL/min/1.73 m²** (normal), Na 135.2, K 4.47, Ca 8.45 mg/dL.
- **Endocrine / Infectious:** **FSH 21.9 mIU/mL** (consistent with peri-/postmenopausal transition); HBsAg Negative, Anti-HCV Negative, HPV Negative.

### Key Clinical Notes & Symptom Timeline
- **~2020 (2 years ago):** Onset of amenorrhea and sleep difficulties; wearing fewer layers.
- **Early 2021 (~1.5 years ago):** Gradual onset of memory complaints and mood lability.
- **10/28/2021 (Major Inflection Point):** Substantial cognitive, behavioral, and functional decline:
  - *Cognitive:* Marked short-term memory loss (forgetting birthdays, failing to recall parents died ~25 years ago, misplacing belongings, repeating questions), home disorientation (urinated on bathroom floor, appeared frightened), occasional failure to recognize familiar faces/younger sibling, organizational decline, intermittent comprehension difficulty.
  - *Functional:* Lost ability to cook independently; requires assistance with showering and dressing; wears diapers intermittently when left alone; sister manages medications.
  - *Psychiatric/Behavioral:* Worsening depressed mood with frequent crying (including over a dog from years ago), apathy/anhedonia, diminished appetite with ~11.3 kg weight loss, anxiety, nightmares, nocturnal talking, **nocturnal visual hallucinations** (seeing people under her bed; familiar family members appearing in her room while trying to sleep; saying *"Leave me alone"* / *"Get out of my room"*), **paranoid ideation** (fear of people entering her room/taking belongings), and one episode of physical agitation (resisted sister entering room, struck sister).
- **05/17/2022 (Neurology Consultation):** MoCA severely impaired (scored 0 in most domains; 1 pt clock contour, correct month, 7 animals); tangential/circumferential speech; disoriented to location/year/date; poor insight/judgment; intact cranial nerves, 5/5 strength, normal reflexes/gait. Diagnosed multimodal cognitive impairment (pseudodementia vs. early-onset dementia in Down syndrome), major depressive symptoms, and untreated OSA. Ordered Head CT (MRI not tolerated), Neuropsychology, and Psychiatry referral.
- **06/07/2022 (Neuropsychology Consultation):** Formal testing (MMSE, WAIS-IV Matrix Reasoning, RBANS, RAPF) showed valid effort and **global severe cognitive impairment** (<1st to ≤2nd percentile across attention, learning/memory, confrontation naming, visuoconstruction, and executive function/processing speed) exceeding what would be expected from normal aging, untreated OSA, or mood disturbance alone—supporting a **dementia diagnosis** (likely early-onset Alzheimer's disease superimposed on Down syndrome).
- **07/25/2022 (Primary Care / Gynecology):** Still awaiting CPAP equipment; labs ordered; Head CT scheduling still pending confirmation.

---

## 2. Clinical Synthesis & Differential Diagnosis

### Characterization of the Neuropsychiatric Syndrome
This 48-year-old woman with Down syndrome presents with a **progressive, multimodal neurocognitive decline** complicated by **prominent depressive symptoms, apathy, anxiety/PTSD-related distress, and predominantly nocturnal visual hallucinations with paranoid ideation**.

### Differential Diagnosis
1. **Major Neurocognitive Disorder (Dementia) in Down Syndrome — Most Likely Early-Onset Alzheimer's Disease (EOAD):**
   - Individuals with trisomy 21 carry three copies of the *APP* (amyloid precursor protein) gene on chromosome 21, conferring near-universal AD neuropathology by age 40 and high clinical dementia incidence in the late 40s.
   - Confirmed by formal neuropsychological testing (06/07/2022) demonstrating global deficits (<1st–2nd percentile) and loss of IADLs/BADLs exceeding mood or sleep apnea effects alone.
2. **Comorbid Major Depressive Disorder (MDD) with Anxious Distress / Trauma-Related Exacerbation:**
   - Strongly supported by frequent crying, apathy, anhedonia, diminished appetite with **11.3 kg (10.8%) weight loss over 5 months**, and unresolved grief/PTSD-related distress regarding her parents' homicide-suicide.
   - Depression in Down syndrome frequently presents with apathy, withdrawal, and functional regression, and significantly amplifies cognitive impairment ("pseudodementia" overlay).
3. **Nocturnal Visual Hallucinations & Paranoid Ideation:**
   - *Sleep-related / OSA-driven perceptual disturbances:* Notably, hallucinations occur **almost exclusively at night while trying to sleep**, accompanied by nightmares and nocturnal talking in the setting of **untreated OSA** (hypnagogic/hypnopompic hallucinations, nocturnal hypoxemia, and sleep fragmentation).
   - *Dementia-related psychosis / misidentification:* Visual hallucinations and misidentification of family members can also occur in neurodegenerative dementia.
   - *Major depression with psychotic features* or *subacute delirium* (though metabolic/infectious labs are reassuring).
4. **Reversible / Modifiable Contributors:**
   - **Untreated Obstructive Sleep Apnea (OSA):** Major reversible contributor to nocturnal hallucinations, nightmares, daytime apathy/hypersomnia, mood lability, and cognitive worsening.
   - **Borderline / Subclinical Hypothyroidism:** TSH 4.44 uIU/mL with normal Free T4 1.06 ng/dL. Autoimmune thyroiditis is highly prevalent in Down syndrome and can worsen depression and cognition.
   - **Peri-/Postmenopausal Transition:** 2 years amenorrhea, FSH 21.9 mIU/mL, contributing to sleep disruption and mood lability.
   - *Ruled out:* B12 deficiency (MMA 0.18 umol/L), folate deficiency, anemia (Hgb 15.5 g/dL), diabetes (A1c 5.5%), and renal failure (Cr 0.87 mg/dL, eGFR 78).

### Factors Relevant to Medication Selection
- **Class III Obesity (BMI 40.04 kg/m²), Borderline Dyslipidemia (TC 201, LDL 129), & Mild Transaminitis (ALT 50.45, AST 45.35):** Strongly contraindicate weight-gaining/metabolically adverse agents (avoid olanzapine, quetiapine, mirtazapine, paroxetine) and hepatically cautioned agents (avoid duloxetine).
- **Cognitive Vulnerability / Dementia:** Strictly avoid anticholinergic medications (no tricyclic antidepressants, paroxetine, or diphenhydramine), which worsen confusion, memory, and hallucinations.
- **Mild Bradycardia (HR 54 bpm) & Fall History:** Require baseline ECG/QTc assessment and minimizing orthostatic/sedating polypharmacy.

---

## 3. Medication & Medical Management Recommendations

### A. Hallucinations: Defer Immediate Antipsychotic vs. Address Underlying Contributors First
- **Recommendation:** **Do NOT initiate an antipsychotic immediately.**
- **Rationale:**
  1. The hallucinations are **predominantly nocturnal and sleep-associated** in the setting of **untreated OSA** and untreated depression.
  2. Antipsychotics carry an **FDA boxed warning for increased mortality in elderly/dementia-related psychosis**, as well as risks of falls (patient already has mild imbalance and 1 prior fall), extrapyramidal symptoms (EPS), sedation, and QTc prolongation.
  3. Given **Class III obesity (BMI 40.04 kg/m²)** and **mild transaminitis/borderline lipids**, avoiding unnecessary metabolic burden is critical.
  4. **First-line approach:** Expedite **CPAP initiation**, treat **depression**, and implement **non-pharmacologic behavioral/environmental strategies** (nightlights, calm caregiver reassurance/reorientation, consistent sleep-wake routine, avoiding confrontation).

### B. Contingency Antipsychotic Recommendation (If Required)
- **Indication for Use:** Only if distressing hallucinations, paranoia, or physical agitation/aggression (e.g., striking caregiver) persist or pose a safety risk **despite CPAP initiation and antidepressant therapy**.
- **Recommended Agent:** **Aripiprazole 2 mg PO once daily** (titrate cautiously to **2–5 mg/day** only if needed; use lowest effective dose).
- **Rationale (Weight & Metabolic Status):** Among atypical antipsychotics, **aripiprazole is relatively weight-neutral** with minimal risk of worsening Class III obesity (BMI 40.04 kg/m²), dyslipidemia, or insulin resistance—making it strongly preferred over olanzapine, quetiapine, or risperidone. Monitor closely for akathisia/EPS, orthostasis, QTc, weight, lipids, and glucose, with periodic reassessment for tapering/discontinuation.

### C. Antidepressant Recommendation & Titration Schedule
- **Recommended Agent:** **Sertraline** (first-line SSRI for depression/apathy in Down syndrome and dementia).
- **Rationale:** Weight-neutral, minimal anticholinergic burden, minimal CYP450 drug-drug interactions, safe in mild transaminitis with conservative dosing, and effective for **MDD, apathy, anxiety, and PTSD-related symptoms**.
- **Titration Schedule:**
  - **Weeks 1–2:** **Sertraline 25 mg PO once daily** (in the morning) to assess tolerability and minimize GI upset or activation.
  - **Weeks 3–4:** Increase to **Sertraline 50 mg PO once daily** if well tolerated.
  - **Weeks 5–8+:** Reassess mood, crying, apathy, appetite, and anxiety at 4–6 weeks. If partial response and well tolerated, may titrate by 25–50 mg increments every 2–4 weeks to a target of **50–100 mg PO daily** (use the lowest effective dose).
- **Current Trazodone (25–50 mg PO QHS):** Continue temporarily for sleep continuity while awaiting CPAP; monitor for morning sedation, orthostasis/falls, and additive serotonergic effects once sertraline is started. Plan to taper/discontinue trazodone once CPAP is established and sleep/mood stabilize.

### D. Addressing Medical Contributors & Diagnostics
1. **Obstructive Sleep Apnea (Urgent):** Expedite delivery and initiation of the **CPAP device** (ordered 03/15/2022, still pending). Provide caregiver (sister) education on mask fitting, desensitization, and adherence strategies.
2. **Thyroid Function (TSH 4.44 uIU/mL, Free T4 1.06 ng/dL):** Repeat **TSH, Free T4, and anti-TPO antibodies** in 6–8 weeks; coordinate with PCP regarding low-dose levothyroxine if TSH rises further or autoimmune thyroiditis is confirmed.
3. **Baseline ECG & Head CT:** Obtain a **baseline ECG** (given HR 54 bpm and psychotropic initiation/contingency planning) and confirm completion/review of the **non-contrast Head CT** ordered 05/17/2022 to exclude structural lesions.
4. **Allergy Reconciliation:** Formally update the EHR allergy module to document **No Known Drug Allergies** (after confirming with patient/sister).

---

## 4. Follow-Up & Caregiver Guidance
- **Psychiatry Follow-Up:** Schedule in **2–4 weeks** after starting sertraline to evaluate tolerability, activation/akathisia, mood, appetite/weight, sleep/CPAP status, nocturnal hallucinations, and caregiver safety; follow every 4–8 weeks thereafter during titration.
- **Caregiver & Safety Support:** Sister should continue supervising medication administration. Implement evening/nighttime environmental modifications (adequate nightlighting, calm redirection, avoiding confrontation). Support the family in establishing a **health care proxy** and financial safeguards as recommended by Neuropsychology.
- **Multidisciplinary Coordination:** Share recommendations with Neurology, Primary Care, and Sleep Medicine to ensure coordinated CPAP initiation, thyroid monitoring, and longitudinal dementia care.