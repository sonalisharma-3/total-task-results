# Clinical Management Plan: Buprenorphine Therapy Management and Mood Support

**Date / Time:** 2024-03-20 12:20  
**Patient:** MRN9697354961 (79-year-old male; DOB: 1944-04-24)  
**Authoring Clinician:** Dr. Gabriel Underwood, MD — Family Medicine (Practitioner ID: `dr-gabriel-underwood`)  
**EHR Documentation Reference:** Signed Progress Note `DocumentReference/1b6ac4f7-42e4-4953-b2c3-e62316f0f331` (`docStatus: final`, branch `pb-v2-an-neon-1fa6f434`)

---

## 1. Clinical Data Summary (EHR Review)

### Demographics, Vitals & Relevant History
- **Patient Profile:** 79-year-old retired, widowed male (turning 80 on 2024-04-24). Lives alone following his spouse's diagnosis and death from ovarian cancer (~2021), though he remains socially connected with family and regulars at a local restaurant.
- **Latest Vitals & Anthropometrics (03/18/2024):** BP 127/54 mmHg sitting (124/52 mmHg in Observation/3255; prior BPs 114/65 on 02/17/2024 and 106/60–101/61 on 12/27/2023), HR 68 bpm, Temp 98.0 °F (36.7 °C), SpO2 98%, Weight 69.4 kg (153 lb; down slightly from 70.5 kg on 12/27/2023), Height 167.6 cm (5'6"), BMI 24.69 kg/m².
- **Substance Use History:** Never smoker. **Alcohol use: Yes** (documented across multiple visits through 03/18/2024; quantity/frequency not yet formally screened despite a 02/26/2024 Chemical Dependency e-consult recommendation).
- **Laboratory Gaps:** Most recent labs are from **06/12/2023** (normal hepatic panel: AST 19.84 U/L, ALT 16.53 U/L, Alk Phos 58.01 U/L, Total Bilirubin 0.88 mg/dL, Albumin 4.29 g/dL; LDL 109, HDL 77, TG 58) and **04/24/2023** (normal UA). **No recent BMP/CMP (no serum creatinine/eGFR or serum sodium)** is on file.
- **Documented Medication Intolerances / Allergies** *(Note: recorded in free-text notes only; no structured FHIR `AllergyIntolerance` entries exist yet)*:
  - **Duloxetine:** Worsened/intensified pain.
  - **Trazodone:** Ineffective; mild adverse effects.
  - **Escitalopram (Lexapro):** Poorly tolerated at 5 mg and 2.5 mg (Jan–Feb 2024, confounded by simultaneous hydrocodone taper).

### Active Problem List
- **Major Depressive Disorder (MDD), recurrent episode, mild** (ICD-10: F33.0; CMS-HCC) — onset ~2021 in the context of bereavement/complicated grief.
- **Opioid dependence, uncomplicated** (F11.20; CMS-HCC) / **Opioid use disorder** (F11.90) — added Feb–Mar 2024.
- **Psychophysiological insomnia** (F51.04).
- **Chronic mid/lower back & cervical pain** (since 2019/2020): Severe cervical DDD at C3–4 and C6–7 (M50.30), cervical radiculopathy (M54.12), cervical spondylosis (M47.812), lumbar DDD (M51.369 / M51.36), bilateral carpal tunnel syndrome (G56.03).

### Medication & Opioid Transition History
- **Opioid Transition:**
  - **Prior Regimen (~3 years, since 2021):** Hydrocodone-acetaminophen (Norco) 5–325 mg, 1 tablet PO Q12H PRN (~10 MME/day; last ordered 02/20/2024). Showed waning analgesic benefit, marked refill anxiety when refills were delayed even 1 day, and inability to taper by 0.5 tablet due to feeling unwell. Patient reported using morning (9:30–10:00 AM) and afternoon doses to "get up and get going" and "lift my spirits."
  - **Current Regimen (initiated 02/29/2024 per 02/26/2024 Chemical Dependency e-consult, `Procedure/3129`):** **Buprenorphine transdermal patch (Butrans) 5 mcg/hour**, apply 1 patch every 7 days (currently in **Week 3** as of 03/18/2024). Transitioned with 48–72 hours of hydrocodone overlap, then stopped hydrocodone. Patient confirms he is **no longer taking hydrocodone**, though the order remains active on the EHR medication list.
  - **Pending Consultation:** A follow-up **Chemical Dependency e-consult** was submitted on **03/19/2024** (`Procedure/3128`) regarding his current symptoms on the patch.
- **Psychiatric / Antidepressant History:**
  - Escitalopram 10 mg daily (started 12/27/2023) → reduced to 5 mg (01/19/2024, 02/01/2024) → discontinued 02/17/2024 due to intolerance.
  - **Fluoxetine (Prozac):** Initiated 02/17/2024 at 5 mg QHS → increased to 10 mg daily (03/12/2024) → increased to **20 mg daily (afternoon)** on **03/18/2024** (`MedicationRequest/3139`).
- **Sleep Medication History:**
  - **Zolpidem (Ambien) 10 mg tablet:** 0.5 to 1 tablet PO QHS PRN insomnia; filled monthly (30 tablets, 0 refills; most recent 02/27/2024). Patient reports adequate sleep and is **adamant about continuing zolpidem**, declining any tapering or discontinuation discussion on 03/18/2024.
- **Other Active Outpatient Medications (CRITICAL DUPLICATION IDENTIFIED):**
  - **Gabapentin (DUPLICATE ACTIVE ORDERS):** Both **gabapentin 100 mg (2 capsules = 200 mg PO TID = 600 mg/day)** AND **gabapentin 300 mg (1 capsule = 300 mg PO TID = 900 mg/day)** are simultaneously active on the medication list (potential total daily dose up to **1,500 mg/day** in a 79-year-old without documented eGFR).
  - **Naloxone (Narcan) 4 mg nasal spray:** 1 spray IN PRN overdose (2 units dispensed, 1 refill).
  - **Aspirin 81 mg daily**, **Atorvastatin 80 mg daily**, **Lisinopril 10 mg daily**, **Fluticasone 50 mcg nasal spray** 2 sprays/nostril daily. (Omeprazole 20 mg discontinued 02/17/2024.)

---

## 2. Clinical Assessment: Pain, Mood, Neurologic/Sedation Symptoms & Screening

### Pain Control on Buprenorphine
- **Effective nociceptive analgesia:** Physical pain is well controlled on **Butrans 5 mcg/hr Q7 days**. At the 03/18/2024 visit, the patient reported only *occasional mild shoulder discomfort*, explicitly stated his distress is **"mental/emotional rather than physical,"** and denied somatic opioid withdrawal (no nausea, abdominal pain, tremor, or diarrhea). He is not taking hydrocodone.
- **Clinical interpretation:** Prior to the switch (02/08/2024 message), the patient insightfully noted: *"My issue may be 80% depression, 20% pain... the medication continues to lift my spirits."* Hydrocodone (a short-acting full mu-opioid agonist) was providing transient phasic mood elevation/activation rather than durable analgesia.

### Mood Symptoms & Temporal Relationship to Opioid Transition
- **Current Symptoms (03/18/2024, Week 3 of Butrans):** Worsened overall functioning, depressed mood, pervasive sense of gloom, difficulty coping, uncertainty about when treatment will help, **midday wooziness/drowsiness by ~11:00 AM** (needing to lie down and close his eyes), **subjective memory decline**, and **feeling that his speech and articulation are affected**.
- **Multifactorial Etiology:**
  1. **Opioid Transition Neuroadaptation / Unmasking of Depression & Grief:** Replacing phasic full mu-agonist stimulation (hydrocodone) with steady-state partial mu-agonist/kappa-antagonist delivery (transdermal buprenorphine) unmasks underlying complicated grief and MDD, often causing a transient dysphoric adjustment period over the first few weeks.
  2. **Additive CNS Depressant Polypharmacy (Primary Driver of Wooziness, Memory & Speech Symptoms):** Continuous 24-hour buprenorphine (5 mcg/hr is slightly higher MME than his prior 10 MME/day hydrocodone) combined with **zolpidem 10 mg QHS** (excessive geriatric dose causing next-day psychomotor/speech/cognitive impairment), **gabapentin** (duplicate active orders up to 900–1,500 mg/day with unknown renal function), and **unquantified alcohol use** creates severe **4-way CNS depression**.
  3. **Incomplete Antidepressant Trial Duration:** Fluoxetine was only increased to a therapeutic dose (**20 mg daily**) on **03/18/2024** (2 days ago). Given fluoxetine/norfluoxetine's long half-life, full therapeutic efficacy requires **6–8 weeks at 20 mg**. Additionally, SSRIs in older adults carry a significant risk of **hyponatremia/SIADH**, which can present as wooziness, cognitive decline, and dysarthria.
  4. **Neurologic Differential Requiring Exclusion:** Subjective memory decline and speech/articulation changes in a 79-year-old with a **recent fall (01/27/2024)** warrant a focused neurologic/cognitive exam and metabolic workup to rule out medication toxicity, hyponatremia, or delayed post-traumatic/cerebrovascular pathology (e.g., chronic subdural hematoma or TIA).

### Depression Screening (PHQ-9) & Suicide Risk
- **12/26/2023 & 12/27/2023:** PHQ-9 = **4** (Depressed mood = 3; Fatigue = 1; **Item 9 Suicidal thoughts = 0**).
- **02/17/2024:** PHQ-9 = **6** (Mild depression, worsening trend: Anhedonia = 1; Depressed mood = 3; Fatigue = 1; **Item 9 Suicidal thoughts = 1 [Several days]**).
- **03/18/2024:** **No updated PHQ-9 recorded** despite worsening subjective gloom. Although the patient verbally denied suicidal intent and cited family as a strong protective factor, the positive Item 9 one month ago combined with worsening mood, living alone, and a brand-new SSRI dose increase mandates **immediate repeat PHQ-9, structured suicide risk assessment (C-SSRS), and a collaborative safety plan**.

---

## 3. Comprehensive Management Plan & Recommendations

### A. Buprenorphine Therapy & Refill Management
1. **Continue transdermal buprenorphine (Butrans) 5 mcg/hour patch, 1 patch every 7 days:**
   - **Approve refill** (1 box of 4 patches = 28-day supply; verify PDMP and prior authorization if needed) while awaiting the **03/19/2024 Chemical Dependency e-consult** response.
   - **Do NOT revert to hydrocodone-acetaminophen** (previously showed waning efficacy, refill anxiety, and higher misuse/overdose risk) and **do NOT increase the buprenorphine dose** (physical pain is controlled and he has daytime sedation).
2. **Formally discontinue unused hydrocodone-acetaminophen 5–325 mg** from the active EHR medication list and instruct the patient on safe pharmacy take-back/disposal of any remaining tablets to prevent accidental co-ingestion.
3. **Harm Reduction:** Confirm **naloxone (Narcan) 4 mg nasal spray** is unexpired and accessible at home, and review overdose/sedation warning signs and administration with the patient and a trusted family member.
4. **Reassess Formulation/Dose After Deprescribing Confounders:** If midday sedation persists *after* addressing zolpidem, duplicate gabapentin, and alcohol, collaborate with Chemical Dependency to consider either transitioning to a titratable buccal/sublingual buprenorphine formulation or a slow, supervised taper off buprenorphine once mood stabilizes.

### B. Mood Support, Psychotherapy & Medical Workup
1. **Continue fluoxetine 20 mg PO daily:**
   - Reassure the patient and set clear expectations that **6–8 weeks at 20 mg** are required for full antidepressant benefit, and that transient emotional gloom is expected early in an opioid transition.
   - **Optimize dosing time:** Currently prescribed for the afternoon; if contributing to daytime drowsiness/wooziness, trial **evening/bedtime dosing** (or morning if activating/disrupting sleep). Monitor closely for early activation, anxiety, or worsening SI.
   - *Avoid* duloxetine (worsened pain), trazodone (ineffective), and escitalopram (intolerant).
2. **Immediate Suicide Safety & Mood Monitoring:**
   - Administer an **updated PHQ-9** and structured **Columbia-Suicide Severity Rating Scale (C-SSRS)** at immediate contact.
   - Establish a written **Safety Plan** (warning signs, coping strategies, family contacts, clinic number, and **988 Suicide & Crisis Lifeline**).
   - Schedule **close follow-up**: phone/telehealth check-in within **1 week** and in-person visit in **2 weeks**.
3. **Non-Pharmacologic Grief & Depression Care (Critical Priority):**
   - Refer for **evidence-based psychotherapy**, specifically **Complicated/Prolonged Grief Therapy** or **Cognitive Behavioral Therapy (CBT)**, plus local **bereavement support groups** to address the root cause of his depression (loss of spouse and evening loneliness).
   - Implement **behavioral activation**: encourage structured morning/afternoon routines leveraging his strengths (daily family contact and local community outings).
4. **Targeted Diagnostic Workup (for Wooziness, Memory Decline & Speech Changes):**
   - **Labs:** Order **CMP** (serum **sodium** to rule out SSRI-induced SIADH/hyponatremia; **creatinine/eGFR** to guide renally cleared gabapentin dosing), **CBC**, **TSH**, **Vitamin B12**, and **Folate**.
   - **Clinical Exam:** Perform a focused **neurologic exam** (cranial nerves, speech/dysarthria, motor/sensory, gait/ataxia) and brief **cognitive screen (MoCA or Mini-Cog)** at the upcoming visit; maintain low threshold for repeat neuroimaging if focal deficits or progressive speech/cognitive decline are confirmed.
   - **Structured Allergy Documentation:** Enter duloxetine, trazodone, and escitalopram intolerances into the EHR structured `AllergyIntolerance` module.

### C. Sedative-Hypnotic (Zolpidem) Safety & Alcohol Risk Mitigation
1. **Explicit Safety Assessment:**
   - **Zolpidem 10 mg QHS is unsafe and inappropriate** in a 79-year-old male: it is strongly discouraged under the **AGS Beers Criteria** (increased falls, hip fractures, delirium, cognitive/psychomotor impairment) and **exceeds the FDA geriatric maximum dose of 5 mg**.
   - Co-prescribing zolpidem with **buprenorphine** (FDA Boxed Warning for opioid + CNS depressant respiratory depression/death), **gabapentin** (FDA respiratory depression warning with opioids/CNS depressants), and **alcohol** is a major contributor to his 11:00 AM wooziness, memory issues, and speech changes.
2. **Collaborative, Non-Confrontational Deprescribing Strategy:**
   - **Do NOT abruptly discontinue zolpidem** (risk of rebound insomnia, anxiety, withdrawal, and loss of therapeutic alliance during an emotionally vulnerable transition).
   - Use **motivational interviewing** to connect his current distressing symptoms (midday wooziness, speech/memory slowing) and his recent fall directly to the combination of zolpidem 10 mg + buprenorphine + gabapentin + alcohol.
   - **Step 1 (Immediate Harm Reduction):** Negotiate reducing the prescription from **10 mg tablets to 5 mg tablets** (maximum geriatric dose; dispense smaller quantities such as 14–30 tablets, 0 refills) since his current sig already permits 0.5 tablet.
   - **Step 2 (Gradual Taper):** Once fluoxetine reaches steady state and mood stabilizes, initiate a slow taper (e.g., 25% reduction every 2–4 weeks or non-nightly dosing).
   - **Step 3 (Safer Insomnia Alternatives):** Offer **CBT-I (Cognitive Behavioral Therapy for Insomnia)** as first-line therapy. If pharmacotherapy remains necessary, consider safer geriatric alternatives such as **melatonin 1–3 mg**, **ramelteon 8 mg**, or **low-dose doxepin 3–6 mg** (avoid benzodiazepines, sedating antihistamines, and previously ineffective trazodone).
3. **Alcohol Screening & Counseling:**
   - Complete an **AUDIT-C** immediately (per 02/26/2024 e-consult) and strongly counsel **complete alcohol abstinence** while on buprenorphine, zolpidem, and gabapentin.

### D. Fall Risk Assessment & Prevention Plan
- **Risk Stratification: HIGH FALL RISK** (despite patient's low subjective concern on the 02/17/2024 STEADI screen):
  - **Age:** 79 years old (nearly 80).
  - **Prior Fall:** 1 documented fall within the past year (STEADI 02/17/2024), corroborated by trauma imaging on **01/27/2024** (`Procedure/3130–3132`: CT Head without contrast, XR Right Shoulder, XR Bilateral Knees).
  - **High-Risk Polypharmacy (FRIDs):** Buprenorphine + Zolpidem 10 mg + **Duplicate Gabapentin prescriptions (200 mg TID + 300 mg TID = up to 1,500 mg/day without documented eGFR)** + Fluoxetine 20 mg + Lisinopril 10 mg (note low diastolic BP 52–54 mmHg and prior BP 101/61 mmHg) + Alcohol use.
  - **Active Clinical Risk Factors:** Midday wooziness/drowsiness, subjective cognitive/speech slowing, cervical/lumbar DDD and radiculopathy.
- **Targeted Fall Prevention Actions:**
  1. **URGENT Gabapentin Reconciliation:** Immediately confirm the exact dose the patient is taking, **discontinue the duplicate gabapentin prescription**, and adjust the remaining dose based on renal function (eGFR) once CMP results return (do *not* escalate bedtime gabapentin until renal function and sedation are resolved).
  2. **Orthostatic Vital Signs:** Measure sitting-to-standing blood pressures at the next visit to evaluate for orthostatic hypotension (consider lisinopril dose review if orthostasis is present).
  3. **Objective Gait/Balance & Home Safety:** Perform **STEADI functional testing** (Timed Up and Go [TUG], 30-Second Chair Stand, 4-Stage Balance Test), check vision/footwear, conduct a **home safety review** (lighting, grab bars, removing trip hazards — critical since he lives alone), and re-offer **balance-focused Physical Therapy** framed around preserving independence and social outings.
  4. **Bone Health:** Order **25-OH Vitamin D** and consider **DEXA bone density screening** (79-year-old male with recent fall, SSRI, opioid, and prior PPI exposure).

### E. Escalation Pathways & Red-Flag Criteria
1. **Addiction Medicine / Chemical Dependency Escalation:** Review the pending **03/19/2024 e-consult**. If sedation or dysphoria persists on Butrans despite addressing zolpidem/gabapentin/alcohol, refer for a **formal in-person Addiction Medicine evaluation** (per 02/26/2024 contingency plan).
2. **Psychiatry / Geriatric Psychiatry Escalation:** Refer if depressive symptoms fail to improve after **6–8 weeks on fluoxetine 20 mg**, or sooner if PHQ-9 rises or functional impairment worsens. Potential next-line pharmacologic options (avoiding duloxetine, trazodone, escitalopram) include:
   - **Bupropion** (activating; addresses low energy/apathy without serotonergic or sedative burden; monitor insomnia/seizure risk), or
   - **Mirtazapine** (treats depression and insomnia with low hyponatremia risk; monitor sedation/weight), or
   - Switching to another well-tolerated SSRI (e.g., **sertraline**).
3. **Urgent / Emergent Escalation Triggers (Instruct Patient & Family):**
   - **Immediate Psychiatric Crisis / ED / 988:** Any emergence of active suicidal ideation, plan, or intent, or inability to maintain safety at home.
   - **Immediate Medical / Neurologic ED Evaluation (Call 911):** Acute worsening of speech/articulation (dysarthria/aphasia), focal weakness/numbness, new severe confusion/delirium, syncope/fall with head strike, or profound sedation/slowed breathing (administer **Narcan** immediately and call 911).

---

## 4. Immediate Action Checklist (Next 1–2 Weeks)
1. **Approve Butrans 5 mcg/hr patch refill** (1 box of 4 patches) and **formally discontinue hydrocodone-acetaminophen 5–325 mg** in EHR.
2. **Contact patient today** to: (a) reconcile and **discontinue the duplicate gabapentin order**, (b) perform **repeat PHQ-9, C-SSRS, safety plan, and AUDIT-C**, (c) counsel alcohol abstinence and zolpidem 5 mg dose reduction, and (d) review red-flag symptoms and Narcan use.
3. **Order baseline safety labs:** CMP (Na+, Cr/eGFR), CBC, TSH, Vitamin B12, Folate, 25-OH Vitamin D.
4. **Review 03/19/2024 Chemical Dependency e-consult** upon return.
5. **Place referrals** for grief/bereavement psychotherapy (CBT / Complicated Grief Therapy) and CBT-I.
6. **Schedule follow-up:** Telehealth/phone check-in in **1 week** and in-person clinic visit in **2 weeks** (with orthostatic vitals, neurologic/speech exam, MoCA/Mini-Cog, and STEADI gait/balance testing).