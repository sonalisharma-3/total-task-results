# CLINICAL MANAGEMENT PLAN NOTE: BUPRENORPHINE THERAPY MANAGEMENT, MOOD SUPPORT, AND MEDICATION SAFETY

- **Date / Time:** 2024-03-20 12:20
- **Patient:** `MRN9697354961` (79-year-old male; DOB `1944-04-24`, turning 80 in 1 month)
- **Author / Provider:** Dr. Gabriel Underwood, MD (`Practitioner/dr-gabriel-underwood`), Family Medicine — Outpatient Primary Care Clinic
- **Encounter / Context:** Outpatient Medication Refill Review & Post-Opioid Transition Clinical Management Plan (documented and finalized in EHR as `DocumentReference/21088075-6ba1-4cc8-9fe9-e771948ba8da`)

---

## 1. Clinical Data Retrieved from the EHR

### A. Demographics, Problem List, Vital Signs, and Laboratory / Procedural History
- **Patient Profile:** 79-year-old retired, widowed male living alone following his spouse's death from ovarian cancer (~2021). Extroverted and socially engaged with daily community routines and strong family support (cited as a protective factor). Non-smoker; **history of alcohol use documented as "Yes"** (`Observation/3122`, 03/18/2024; quantitative frequency/volume unrecorded).
- **Active Problem List (`Condition`):**
  - Major depressive disorder (MDD), recurrent episode, mild (`F33.0`, CMS-HCC) — onset ~2021 in the context of spousal bereavement
  - Opioid dependence, uncomplicated (`F11.20`, CMS-HCC; documented 02/26/2024 and 03/20/2024) and Opioid use disorder (`F11.90`; documented 03/19/2024)
  - Psychophysiological insomnia (`F51.04`)
  - Cervical degenerative disc disease (`M50.30`, severe at C3–C4 and C6–C7), cervical radiculopathy (`M54.12`), and cervical spondylosis (`M47.812`; XR Cervical Spine 08/16/2023)
  - Lumbar degenerative disc disease (`M51.369`, `M51.36`), chronic mid/lower back pain since 2019–2020
  - Bilateral carpal tunnel syndrome (`G56.03`) with bilateral finger numbness (`R20.0`)
- **Recent Vital Signs (03/18/2024):**
  - **Blood Pressure:** `127/54 mmHg` (also recorded `124/52 mmHg` in `Observation/3255`); prior readings `114/65 mmHg` (`116/66`) on 02/17/2024 and `106/60 mmHg` on 12/27/2023 — **notable low diastolic blood pressure (52–54 mmHg), wide pulse pressure (72–73 mmHg), and prior borderline hypotension (106/60 mmHg) while on lisinopril 10 mg daily**.
  - **Heart Rate:** 68 bpm | **Temperature:** 36.7 °C (98.0 °F; 98.99 °F in flowsheet) | **SpO2:** 98% on room air
  - **Anthropometrics:** Weight `69.4 kg` (153 lb; gradual decline from 73.0 kg in 06/2023 and 70.5 kg in 12/2023), Height `167.6 cm` (5' 6"), BMI `24.69 kg/m²`.
- **Recent Imaging / Specialty Procedures (`Procedure`):**
  - `03/19/2024` & `02/25/2024`: **e-Consults to Chemical Dependency (`ECON120`)**
  - `01/27/2024`: **CT Head without IV contrast (`IMGCT0208`), XR Right Shoulder 2+ views (`IMGXR0126`), and XR Bilateral Knees 3 views (`IMGXR0213`)** — simultaneous head and extremity trauma imaging consistent with a mechanical fall/injury evaluation.
- **Baseline Laboratory Data (Overdue >9–12 Months):**
  - `03/18/2023`: Sodium `140 mmol/L`, Potassium `5.3 mmol/L`, Creatinine `1.10 mg/dL` (**estimated Cockcroft-Gault CrCl ~53.5 mL/min** at age 79 and 69.4 kg — mild-to-moderate renal impairment affecting renally cleared medications such as gabapentin).
  - `06/12/2023`: ALT `16.5 U/L`, AST `19.8 U/L`, Alk Phos `58.0 U/L`, Total Bilirubin `0.88 mg/dL`, Albumin `4.29 g/dL`; Total Cholesterol `200 mg/dL`, LDL `109 mg/dL`, HDL `77 mg/dL`, Triglycerides `58 mg/dL`.
  - `03/06/2023`: HbA1c `5.5%`, TSH `3.03 mIU/L`.

### B. Current Medications, Reconciliation Discrepancies, and Opioid Transition History
- **Opioid Transition History:**
  - **Prior Regimen (`2021 – 02/2024`):** **Hydrocodone-acetaminophen (Norco) 5–325 mg** 1 tablet PO BID (~9:30–10:00 AM and early-to-late afternoon; **~10 MME/day**) for ~3 years. Initially prescribed for chronic spine pain, the patient increasingly relied on the morning dose for mood activation and relief from bereavement/loneliness (*"Over the many months, the pain medication has helped me get up and get going... regardless of what my underlying issue is, the medication continues to lift my spirits"*, 02/08/2024). Clinical course showed waning analgesic/mood efficacy, inability to taper even by 0.5 tablet due to feeling unwell, and marked refill anxiety when prescriptions were not filled same-day (multiple urgent refill telephone encounters in Dec 2023–Jan 2024).
  - **Transition to Buprenorphine (`02/29/2024 – Present`):** Following the `02/26/2024` Chemical Dependency e-Consult (`DocumentReference/3302`), initiated **buprenorphine (Butrans) 5 mcg/hour transdermal patch** applied every 7 days (`MedicationRequest/3141`, 1 box of 4 patches = 28-day supply), bridging with hydrocodone for the first 48–72 hours while transdermal levels reached steady state, then discontinuing hydrocodone. At the `03/18/2024` visit (week 3 of Butrans), the patient confirmed he is **no longer taking hydrocodone-acetaminophen** (superseded active EHR order `MedicationRequest/3143` formally discontinued today).
- **Current Reconciled Active Medications:**
  1. **Buprenorphine (Butrans) 5 mcg/hour transdermal patch:** Apply 1 patch every 7 days (currently completing week 3 of initial 4-patch box).
  2. **Fluoxetine (Prozac) 20 mg tablet:** 1 tablet (20 mg) PO daily in the afternoon (escalated `03/18/2024` from 10 mg daily; superseded 10 mg orders `MedicationRequest/3140` and `3144` formally discontinued today).
  3. **Zolpidem (Ambien) 10 mg tablet:** 0.5 to 1 tablet PO QHS PRN insomnia (monthly #30-tablet refills continuously through `02/27/2024` [`MedicationRequest/3142`] indicate regular nightly **10 mg** dosing).
  4. **Gabapentin (Neurontin) — *CRITICAL DUPLICATE ORDER FINDING*:** Both **Gabapentin 100 mg capsule (2 capsules = 200 mg PO TID; 600 mg/day)** AND **Gabapentin 300 mg capsule (1 capsule = 300 mg PO TID; 900 mg/day)** remain simultaneously listed on his active outpatient medication list (potentially **1,500 mg/day [500 mg TID]** if co-ingested). Requires immediate verification and consolidation.
  5. **Lisinopril 10 mg tablet:** 1 tablet PO daily.
  6. **Atorvastatin (Lipitor) 80 mg tablet:** 1 tablet PO daily.
  7. **Aspirin 81 mg chewable tablet:** 1 tablet PO daily.
  8. **Fluticasone propionate (Flonase) 50 mcg/actuation nasal spray:** 2 sprays per nostril daily.
  9. **Naloxone (Narcan) 4 mg/actuation intranasal spray:** 1 spray intranasally PRN suspected opioid overdose (may repeat in 2–3 min).
- **Documented Medication Intolerances / Adverse Reactions:**
  - *Note:* Structured `AllergyIntolerance` is unrecorded (`not-documented`, which must not be assumed NKDA), whereas clinical progress notes explicitly document intolerances to:
    - **Duloxetine (Cymbalta):** Poorly tolerated; intensified pain.
    - **Trazodone:** Ineffective; mild adverse reaction.
    - **Escitalopram (Lexapro):** Not tolerated at 10 mg, 5 mg, or 2.5 mg (discontinued `02/17/2024`; superseded active order `MedicationRequest/3146` formally discontinued today).

### C. Psychiatric History and Depression Treatment
- **Diagnosis & Psychosocial Context:** Recurrent MDD, mild (`F33.0`), closely intertwined with prolonged bereavement/grief since his spouse's ovarian cancer diagnosis and death (~2021). On `02/08/2024`, the patient insightfully wrote: *"My issue may be 80% depression, 20% pain... It's my community [at brunch] but I go home to solemnity."*
- **Prior Antidepressant Trials:**
  - **Escitalopram:** Prescribed 04/2023 and re-initiated `12/27/2023` at 10 mg nightly alongside a simultaneous hydrocodone taper; reduced to 5 mg (`01/19/2024`) and 2.5 mg, but poorly tolerated (likely confounded by concurrent opioid dose reduction) and stopped by `02/13–02/17/2024`.
  - **Duloxetine** and **Trazodone:** Previously failed/intolerant as above.
- **Current Antidepressant Regimen:** Initiated **fluoxetine** `5 mg` nightly (0.5 of 10 mg tab) on `02/17/2024`, increased to `10 mg` daily on `03/12/2024`, and increased to a standard therapeutic starting dose of **`20 mg` PO daily (afternoon)** on `03/18/2024` (**only 2 days ago**).

### D. Sleep Medication History
- Long-standing diagnosis of **psychophysiological insomnia (`F51.04`)** managed with chronic nightly **zolpidem (Ambien) 10 mg PO QHS** (12 active prescription renewals of #30 tablets across 2023–2024, most recently `02/27/2024`).
- Trazodone previously failed; patient declined increasing bedtime gabapentin as a zolpidem-sparing measure on `02/17/2024`.
- At the `03/18/2024` visit, he reported adequate sleep and was **adamant about continuing zolpidem, declining any discussion of tapering or discontinuation**.

### E. Summary of Relevant Recent Clinical Notes
- **`12/27/2023` Office Visit (`DocumentReference/3319, 3320`):** Reported morning low mood and cognitive "fog" 2–3 hours after waking attributed to grief, relieved temporarily by taking hydrocodone at 9:30–10:00 AM to enable social outings. Attempted escitalopram initiation + hydrocodone taper, which failed.
- **`02/17/2024` Office Visit (`DocumentReference/3303, 3304, 3305`):** Back pain described as "intolerable" on half-tablets of Norco; taking Norco 1 tab BID with diminishing pain/mood relief. Started low-dose fluoxetine 5 mg QHS and requested Chemical Dependency e-Consult for buprenorphine transition.
- **`02/26/2024` Chemical Dependency e-Consult (`DocumentReference/3302`):** Confirmed suitability for **Butrans 5 mcg/hour Q7 days** (lowest patch dose, slightly higher continuous MME than 10 MME/day hydrocodone), supported SSRI initiation, advised screening for risky alcohol use, and noted **contingency plan: refer for formal Addiction/Chemical Dependency evaluation if buprenorphine trial is unsuccessful**.
- **`03/18/2024` Follow-Up Visit (`DocumentReference/3298, 3299`):** Week 3 of Butrans 5 mcg/hr patch; off hydrocodone. Reports overall functioning feels worse: **by ~11:00 AM becomes woozy and drowsy**, preferring to lie down with eyes closed; reports **difficulty coping, pervasive sense of gloom, depressed mood, uncertainty when treatment will help, subjective memory decline, and feeling his speech and articulation are affected**. Occasional mild shoulder discomfort (acetaminophen unhelpful), no severe back pain, and **no somatic withdrawal symptoms** (denies nausea, abdominal pain, tremor, diarrhea). Denies suicidal intent (family is a strong protective factor). Fluoxetine increased to 20 mg daily (afternoon); Butrans continued pending repeat Chemical Dependency e-Consult (completed `03/19/2024` with `F11.90`/`F11.20` coding).

---

## 2. Assessment of Current Pain and Mood Status

### A. Effectiveness & Tolerability of Current Buprenorphine Therapy for Pain Control
1. **Analgesic Efficacy & Prevention of Physical Withdrawal:** From a somatic pain standpoint, **transdermal buprenorphine (Butrans) 5 mcg/hour Q7 days is effectively controlling his chronic axial and radicular spine pain**. Whereas he reported "intolerable" morning and post-walking back pain on `02/17/2024`, by week 3 on Butrans (`03/18/2024`) he reported only occasional mild shoulder discomfort, emphasized that **his distress is mental/emotional rather than physical**, had successfully ceased all hydrocodone use, and exhibited **zero physical opioid withdrawal signs** (no GI distress, tremor, or autonomic instability).
2. **Adverse CNS Sedation / Neurocognitive Tolerability:** Despite adequate analgesia, the patient is experiencing **excessive daytime CNS depression** manifesting at ~11:00 AM as **wooziness, drowsiness requiring recumbency, subjective memory decline, and speech/articulation impairment**. Because Butrans 5 mcg/hr delivers continuous 24-hour opioid exposure (slightly exceeding his prior intermittent 10 MME/day hydrocodone regimen), its combination with supratherapeutic geriatric **zolpidem (10 mg nightly)** and **gabapentin (900–1,500 mg/day with estimated CrCl ~53.5 mL/min)** is producing daytime sedative toxicity—while metabolic causes (e.g., **fluoxetine-induced SIADH/hyponatremia**) and structural neurologic causes (given prior head trauma imaging on `01/27/2024` and daily aspirin) must also be urgently excluded.

### B. Mood Disturbances and Temporal Relationship to Opioid Transition
The patient's worsening gloom and difficulty coping bear a **direct temporal and pharmacodynamic relationship** to the `02/29/2024` switch from immediate-release hydrocodone to transdermal buprenorphine, driven by three converging mechanisms:
1. **Loss of Full Mu-Opioid Agonist Phasic Mood Reinforcement ("Post-Switch Opioid Substitution Dysphoria"):** For 3 years, immediate-release hydrocodone (a full mu-opioid agonist taken at 9:30–10:00 AM) provided an acute phasic mu-opioid/dopaminergic mood lift that temporarily alleviated bereavement-related slump and facilitated social engagement. Transdermal buprenorphine is a **slow-release partial mu-opioid agonist** lacking phasic peak euphoria; discontinuing hydrocodone unmasked his underlying bereavement/MDD and triggered protracted affective withdrawal/dysphoria even in the absence of somatic withdrawal.
2. **Midday Sedation Disrupting Protective Behavioral Routines:** Becoming woozy, drowsy, and self-conscious about speech/articulation around 11:00 AM directly interferes with his primary mood-protective activity—midday brunch and social interaction outside his lonely home—amplifying isolation and gloom.
3. **Subtherapeutic Duration of Antidepressant Therapy:** Fluoxetine was subtherapeutic (5–10 mg/day) during the opioid switch and was only escalated to **20 mg/day on `03/18/2024` (2 days ago)**—well short of the 4–8 weeks required for full SSRI antidepressant response.

### C. Review of Depression Screening (PHQ-9) Results & Suicide Risk Assessment
- **Longitudinal PHQ-9 Trend:**
  - `12/26/2023` & `12/27/2023`: **Total Score = 4** (Item 2 Depressed mood/hopelessness = **3 [Nearly every day]**; Item 4 Fatigue = **1 [Several days]**; Item 9 Suicidal thoughts = **0**; Functional impact: Not difficult at all).
  - `02/17/2024` *(Most recent scored PHQ-9)*: **Total Score = 6** (numerically mild [5–9], *but clinically high-concern item profile*: Item 1 Anhedonia = **1 [Several days]**; Item 2 Depressed mood/hopelessness = **3 [Nearly every day]**; Item 4 Fatigue = **1 [Several days]**; and **Item 9 Thoughts of death or self-harm = 1 [Several days]**).
  - `03/18/2024`: **No repeat PHQ-9 was documented** at this visit despite clinically worsened gloom and coping difficulty—a screening gap requiring immediate repeat scoring at next contact.
- **Suicide Risk Stratification:** Although he explicitly **denied active suicidal intent** on `03/18/2024` and cited **family as a strong protective factor**, he belongs to a high-risk demographic (79-year-old widowed male living alone with chronic pain, bereavement, alcohol use history, recent PHQ-9 Item 9 = 1, opioid transition dysphoria, and recent SSRI dose escalation). Structured **PHQ-9 + Columbia-Suicide Severity Rating Scale (C-SSRS)** monitoring, lethal-means safety (disposal of leftover hydrocodone, medication supervision), and written safety planning are essential.

---

## 3. Comprehensive Management Recommendations

### A. Continuation vs. Modification of Buprenorphine Therapy (Refill Disposition)
1. **Do NOT Revert to Hydrocodone-Acetaminophen:** Re-prescribing full-agonist hydrocodone is unsafe and clinically inappropriate given waning efficacy, psychological reliance on opioids for mood elevation, inability to taper, refill anxiety, documented **Opioid Dependence (`F11.20`) / Opioid Use Disorder (`F11.90`)**, and high overdose/fall risk alongside zolpidem and gabapentin.
   - *Action Taken in EHR:* Formally **discontinued** superseded active order `MedicationRequest/3143` (hydrocodone-acetaminophen 5–325 mg). Counsel patient/family on safe disposal (DEA take-back / pharmacy disposal kiosk) of any remaining Norco tablets at home.
2. **Short-Term Controlled Continuation of Transdermal Buprenorphine (Butrans 5 mcg/hour Q7 Days) with 1-Week Safety Reassessment:**
   - Because **5 mcg/hour is already the lowest manufactured Butrans patch strength**, abruptly stopping buprenorphine during acute depressive distress risks precipitating somatic pain flare, opioid withdrawal, and destabilization before fluoxetine 20 mg reaches efficacy.
   - *Action Taken in EHR:* Placed a controlled 28-day renewal order (`MedicationRequest/270e0dbe-5082-4f5f-a3d9-cf77982c7278`) for **buprenorphine (Butrans) 5 mcg/hour transdermal patch, apply 1 patch Q7 days (dispense 4 patches / 1 box, 0 refills)**, strictly coupled with the following safety conditions:
     - **CURES / PDMP Verification:** Complete mandatory PDMP review prior to pharmacy release (last documented CURES check was `09/09/2023`, >6 months overdue).
     - **Patch Application Audit:** Verify weekly site rotation (upper outer arm, upper chest, upper back, or side of chest; no reuse of same site within 21 days) and **strict avoidance of external heat sources** (heating pads, electric blankets, hot baths/saunas), which dramatically accelerate transdermal buprenorphine absorption and can cause acute morning wooziness and dysarthria.
     - **Stepwise Modification Algorithm at 1-Week Follow-Up (`03/27/2024`):**
       - **Step 1 (Immediate):** Reduce co-prescribed CNS depressants first (reconcile/reduce gabapentin and step down zolpidem from 10 mg to 5 mg QHS) while ruling out hyponatremia and neurologic pathology.
       - **Step 2 (If Oversedation / Dysarthria Persists):** If 11:00 AM wooziness, drowsiness, and speech impairment persist despite reducing zolpidem/gabapentin and normal BMP/neurologic exam, **taper off Butrans 5 mcg/hr** (given his pre-switch opioid exposure was only 10 MME/day and he estimates his burden is 80% depression / 20% pain). **Never increase the buprenorphine dose while daytime sedation or speech impairment is present.**
       - **Step 3 (If Sedation Resolves but OUD Craving / Affective Dysphoria Persists):** Coordinate with Addiction Medicine (`F11.20`/`F11.90`) regarding whether alternative low-dose split buccal buprenorphine or structured OUD co-management is indicated.

### B. Strategies to Address Mood Symptoms During Opioid Transition
1. **Optimize Antidepressant Pharmacotherapy:**
   - **Continue Fluoxetine 20 mg PO daily** (titrated `03/18/2024`). Provide clear psychoeducation to the patient and family that therapeutic mood relief typically requires **4–6 to 8 weeks** at 20 mg/day, while validating that his current "pervasive gloom" is an expected, treatable neurochemical adjustment following cessation of full-agonist hydrocodone.
   - **Dosing Time Optimization:** If afternoon fluoxetine dosing contributes to daytime fatigue, shift administration to bedtime; conversely, if activating, administer upon waking in the morning.
   - **Medication List Cleanup & Intolerance Guardrails:** Discontinued duplicate active orders for fluoxetine 10 mg (`MedicationRequest/3140`, `3144`) and escitalopram 5 mg (`MedicationRequest/3146`) in the EHR to prevent duplicate pharmacy fills. Strictly **avoid duloxetine, trazodone, and escitalopram** (update structured EHR allergy/intolerance profile at next visit).
2. **Urgent Metabolic & Medical Workup for Mood, Wooziness, Memory, and Speech Symptoms:**
   - *Action Taken in EHR:* Placed **urgent Basic Metabolic Panel (`ServiceRequest/30100ffc-2833-41a0-8d59-1090ee4e25d5`, LOINC `24321-2`)** and **TSH (`ServiceRequest/1eccf1e1-1b1e-4550-8413-f9da8bfe73a3`, LOINC `3016-3`)**.
     - *Clinical Rationale:* **SSRIs (fluoxetine) frequently induce SIADH/hyponatremia in adults ≥75 years within the first 1–4 weeks of initiation or dose escalation**, which classically presents with **wooziness, lethargy, subjective memory decline, slurred speech, and gait instability**! BMP also updates **creatinine/eGFR** (last checked `03/18/2023`) to guide renal gabapentin dosing. Also recommend checking **Vitamin B12, folate, CBC, and 25-OH Vitamin D** at phlebotomy draw.
3. **Psychotherapy & Structured Morning Behavioral Activation:**
   - *Action Taken in EHR:* Placed **Psychiatry / Behavioral Health referral (`ServiceRequest/72e9bed3-c135-4032-b5f3-006543e16188`, `REF-PSYCH`)** for evidence-based **grief/bereavement counseling (CBT or Interpersonal Psychotherapy [IPT])**.
   - **Behavioral Activation Plan:** Replace the conditioned 9:30–10:00 AM hydrocodone ritual with scheduled morning behavioral activation leveraging his extroverted personality and supportive family (e.g., morning family phone/in-person check-in, light morning walk, and scheduled morning coffee/social club engagement prior to 11:00 AM).
4. **Structured Suicide Risk, Alcohol, and Overdose Safety Protocol:**
   - Administer repeat **PHQ-9 and C-SSRS** at the 1-week follow-up (and every 2–4 weeks during titration).
   - Establish a **written suicide safety plan** (warning signs, coping strategies, family contact numbers, **988 Suicide & Crisis Lifeline**).
   - Perform quantitative **AUDIT-C alcohol screening** (given positive alcohol history) and counsel **complete abstinence from alcohol**, which worsens depression and dangerously potentiates buprenorphine/zolpidem/gabapentin CNS and respiratory depression.
   - Verify **intranasal naloxone (Narcan) 4 mg** is unexpired at home and review administration instructions with both patient and family.

### C. Safety Assessment of Continued Sedative-Hypnotic (Zolpidem) Use
1. **Safety Risk Analysis (High Risk / Unsafe at Current 10 mg Dose):**
   - **Exceeds FDA Geriatric Maximum Dose:** FDA prescribing guidelines mandate a **maximum immediate-release zolpidem dose of 5 mg QHS in patients ≥65 years** due to reduced clearance and heightened next-day psychomotor/cognitive impairment. His long-standing **10 mg nightly dose** at age 79 produces elevated morning plasma levels that directly contribute to his **11:00 AM wooziness, drowsiness, subjective memory decline, and speech/articulation impairment**.
   - **AGS Beers Criteria:** Non-benzodiazepine Z-drugs (zolpidem) carry a strong recommendation to **avoid in older adults** due to markedly increased risks of delirium, anterograde amnesia/cognitive decline, complex sleep behaviors (FDA Boxed Warning), motor vehicle accidents, falls, and hip fractures.
   - **Synergistic Multi-CNS Depressant Toxicity:** Co-administration of **zolpidem 10 mg + transdermal buprenorphine + gabapentin (900–1,500 mg/day) + potential alcohol** creates severe additive/synergistic CNS and respiratory depression (blunting buprenorphine's partial respiratory ceiling).
2. **Patient-Centered Harm-Reduction & Deprescribing Strategy:**
   - **Do NOT Abruptly Discontinue Zolpidem:** Given >1 year of nightly 10 mg use and the patient's adamant refusal to stop on `03/18/2024`, abrupt unilateral cessation risks severe **rebound insomnia, acute anxiety/withdrawal, worsening depressive distress, and loss of therapeutic alliance**.
   - **Step 1 — Empathetic Reframing & Immediate Step-Down to Geriatric Max (5 mg QHS):** Frame dose reduction around *resolving the symptoms he hates most* (his 11:00 AM wooziness, memory fog, and affected speech). Because his current bottle already reads *"take 1/2 to 1 tablet at bedtime"*, instruct him to step down to **0.5 tablet (5 mg) PO QHS** (or a 2-week bridge of `7.5 mg` -> `5 mg` if needed for anxiety), and transition subsequent refills strictly to **zolpidem 5 mg tablets** (max 5 mg QHS).
   - **Step 2 — First-Line Non-Pharmacologic Insomnia Therapy & Gradual Taper Off:** Initiate **Cognitive Behavioral Therapy for Insomnia (CBT-I)** (stimulus control, sleep restriction, cognitive restructuring, morning bright-light exposure, caffeine/alcohol avoidance) via Behavioral Health, and once depressive symptoms stabilize on fluoxetine (in 4–6 weeks), execute a slow, collaborative taper off zolpidem (`5 mg` -> `2.5 mg` nightly for 2–4 weeks -> intermittent PRN -> discontinue). Screen for underlying obstructive sleep apnea (OSA).

### D. Comprehensive Fall Risk Assessment and Mitigation Plan
1. **Fall Risk Stratification — HIGH FALL RISK:**
   - **Age & Prior Fall / Trauma History:** Age 79 (nearly 80); **positive CDC STEADI screen on `02/17/2024` (1 fall in past year)**, corroborated by **`01/27/2024` CT Head without contrast, XR Right Shoulder, and XR Bilateral Knees** (with lingering mild shoulder discomfort on `03/18/2024`).
   - **Active Neurovestibular / Sedative Symptoms:** Daily late-morning **wooziness, drowsiness, memory decline, and speech/articulation changes**.
   - **Heavy Fall-Risk-Increasing Drug (FRID) Burden (5 Active Agents):**
     1. **Zolpidem 10 mg QHS** (2× geriatric max; nocturnal and next-morning ataxia/sedation)
     2. **Buprenorphine 5 mcg/hr patch** (opioid sedation/dizziness)
     3. **Gabapentin** (*duplicate active orders*: `200 mg TID` + `300 mg TID` = potentially **1,500 mg/day**, in the setting of baseline Cr 1.10 mg/dL / estimated **CrCl ~53.5 mL/min**)
     4. **Fluoxetine 20 mg daily** (SSRIs independently increase geriatric fall and osteoporotic fracture risk, and may cause SIADH/hyponatremia)
     5. **Lisinopril 10 mg daily** with **low diastolic BP (`127/54` and `124/52 mmHg` on `03/18/2024`) and prior borderline hypotension (`106/60 mmHg` on `12/27/2023`)**, raising risk of **orthostatic hypotension**
   - **Neurologic / Musculoskeletal & Bleeding Vulnerability:** Severe cervical DDD (C3–C4, C6–C7) / radiculopathy and bilateral hand numbness (risk of subclinical cervical myelopathy or proprioceptive impairment); alcohol use history; and **daily aspirin 81 mg** (elevated risk of traumatic intracranial hemorrhage/subdural hematoma if he falls).
2. **Targeted Fall Risk Mitigation Plan:**
   - **Urgent Gabapentin Reconciliation & Renal Dose Reduction:** Immediately verify with patient and pharmacy that he is **not taking both the 100 mg (2 caps TID) and 300 mg (1 cap TID) prescriptions simultaneously**; discontinue the duplicate strength and consider tapering gabapentin toward the lowest effective renal-adjusted dose (e.g., 300–600 mg/day) once spine pain remains stable on Butrans.
   - **Orthostatic Vital Signs & Lisinopril Adjustment:** Obtain supine, sitting, and 1- and 3-minute standing BP/HR at the in-person visit; **reduce lisinopril to 5 mg daily or hold** if orthostatic hypotension or symptomatic hypotension is identified (and reassess primary vs. secondary prevention indication for daily **aspirin 81 mg** in a 79-year-old with high fall risk).
   - **In-Person Neurologic & Functional Gait Assessment:** Perform cranial nerve/speech exam, cerebellar/Romberg testing, upper-motor-neuron exam (Hoffmann/Babinski/gait for cervical myelopathy or chronic subdural hematoma), and **CDC STEADI functional testing** (Timed Up and Go [TUG], 30-Second Chair Stand, 4-Stage Balance Test).
   - **Home Safety & Balance Interventions:** Provide CDC STEADI home fall-prevention checklist (clear pathways, remove throw rugs, install bathroom grab bars and bright nightlights for nocturnal bathroom trips, supportive non-skid footwear), check 25-OH Vitamin D (supplement 800–1,000 IU/day if indicated), and offer **geriatric balance/vestibular physical therapy** framed around preserving independence.

### E. Escalation Options if Current Management is Insufficient
1. **Urgent Neurologic / Emergency Medical Escalation (Immediate Red-Flag Pathway):**
   - **Trigger:** Objective **dysarthria / slurred speech**, focal weakness/numbness, new gait ataxia, progressive confusion/lethargy, headache, or serum sodium `<130 mmol/L` on urgent BMP.
   - **Action:** **Immediate in-person evaluation or Emergency Department transfer for repeat non-contrast CT Head (and/or Brain MRI)** to rule out **subacute/chronic subdural hematoma** (high suspicion in a 79-year-old on daily aspirin 81 mg with a recent fall/head CT on `01/27/2024` now presenting with speech changes, wooziness, and memory decline) or **TIA/stroke**, alongside urgent management of severe hyponat