# Psychiatry Consultation & Medication Management Recommendation

**Patient:** `Patient/MRN5398432401` (64-year-old female, DOB: `1958-10-24`)  
**Consultation Date/Time:** `2023-03-15T07:00:00-07:00`  
**Consulting Psychiatrist:** Kyle Tucker, MD (`Practitioner/dr-kyle-tucker`)  
**EHR Documentation:** Signed as `final` in `DocumentReference/285cf407-acd3-42c1-bdb2-ff90ae694c68` (branch `pb-v2-an-hydrogen-2ca2b948`)

---

## 1. Review of Psychiatric History & Comorbidities

### Psychiatric Diagnoses & Symptom Trajectory
- **Major Depressive Disorder (MDD):** Documented as *Major depressive disorder, single episode, severe without psychotic features* (`F32.2`) and *Depression, unspecified* (`F32.A`).
  - **PHQ-9 Scores (per `DocumentReference/197237`, `197238`):**
    - `02/17/2022`: **22** (Severe; suicidal ideation item #9 = 1 "several days"; functional impact: *extremely difficult*)
    - `06/27/2022`: **20** (Severe; SI item #9 = 0; functional impact: *extremely difficult*)
    - `11/01/2022`: **16** (Moderately severe; SI item #9 = 0; sleep disturbance = 3, low energy = 3, anhedonia = 2, depressed mood = 2, poor concentration = 2, psychomotor changes = 2; functional impact: *extremely difficult*)
  - **Current Status:** Primary care reports **worsening depressive symptoms** despite ongoing pharmacotherapy.
- **Anxiety Disorders:** *Generalized anxiety disorder / Anxiety state* (`F41.1`, `F41.9`, `F41.8`).
- **Sleep & Parasomnia Disorders:**
  - *Obstructive sleep apnea* (`G47.33`; prior in-lab PSG on `03/22/2013` showed AHI 15.6, supine AHI 25, nadir SpO₂ 90%, PLMI 20.2; home sleep test on `02/27/2022` showed pAHI 1.6/h, nadir SpO₂ 89%; no active PAP data; repeat in-lab PSG reordered `02/21/2023`).
  - *Somnolence* (`R40.0`; sleeping up to 24 hours with extreme difficulty awakening, alternating with up to 48 hours without sleep).
  - *Circadian rhythm sleep disorder, irregular sleep-wake type* (`G47.23`), *Psychophysiologic insomnia* (`F51.04`), and *Nightmare disorder* (`F51.5`).

### Current & Past Psychiatric Medications
- **Current Regimen:**
  - **Venlafaxine ER (Effexor XR) 225 mg PO daily** (combined 150 mg CP24 + 75 mg ER capsule; active since at least `2022-03-16`, refilled `2023-03-01`).
  - **Clonazepam 1 mg PO twice daily** (2 mg/day total; active since at least `2022-04-08`, refilled `2023-03-01`).
- **Past Antidepressant Trials:**
  - **Bupropion (~2016):** Discontinued due to **paradoxical sleepiness/sedation**.
  - **Duloxetine:** Trialed at **30 mg daily only** (subtherapeutic dose; target for MDD is 60 mg/day).
- **Psychotherapy:** `12/29/2022` progress note mentions ongoing psychotherapy with a therapist, though current frequency and modality are not detailed. A `03/16/2022` referral to psychiatry (`Procedure/196242`) is on file.

### Medical Comorbidities, Labs, & Allergies Influencing Medication Choice
- **Uncontrolled Hypertension (`I10`):** Recent readings `169/92` (`12/05/2022`), `167/97`, `153/113`, `172/96`. Currently on amlodipine 5 mg daily and oral minoxidil 2.5 mg daily (prescribed `02/02/2023` for androgenetic alopecia).
- **Subclinical Hypothyroidism (`E03.8`):** TSH `3.16 uIU/mL` (`12/06/2022`) and `3.32` (`12/05/2022`). Levothyroxine was increased from 25 mcg to **50 mcg daily** (`12/14/2022`), with no repeat TSH/free T4 on file since the dose increase.
- **Neurologic / Cerebrovascular History:**
  - **Punctate left thalamic infarct (`10/2022`)** / ?TIA (`I63.9`).
  - **Left cavernous sinus meningioma** (`D32.9`; stable, last imaged ~1 year ago; follow-up MRI with FIESTA sequence requested `03/13/2023`).
  - **Suspected trigeminal neuralgia** (`03/09/2023`–`03/14/2023` telephone encounters): Severe left nasal/jaw stabbing pain triggered by airflow; attending considering **carbamazepine 100 mg BID** pending video visit.
- **Oncologic History:** Left breast cancer (`Z85.3`, 2004, s/p lumpectomy, chemotherapy, and radiation).
- **GI / Chronic Pain / Polypharmacy:** GERD/Barrett esophagus history (omeprazole 40 mg BID, sucralfate PRN), IBS/constipation (dicyclomine 10 mg QID PRN, prucalopride 1 mg daily, senna BID), chronic back/shoulder/mandibular pain (**acetaminophen-codeine 300-30 mg Q8H PRN**, **baclofen 10 mg TID**), nausea/migraine (**promethazine 25 mg Q8H PRN**), iron deficiency anemia history (Hgb `13.59 g/dL`, ferritin `116.01 ng/mL` on `12/06/2022`, on ferrous sulfate Q48H).
- **Social History:** Lives alone; **45 pack-year cigarette smoking history** (1 ppd since 1975); denies alcohol or illicit drug use.
- **Relevant Labs (`12/06/2022` unless noted):**
  - Renal: Creatinine `1.0 mg/dL`, BUN `9.35 mg/dL`, eGFR `63 mL/min/1.73m²` (CKD-EPI 2021).
  - Hepatic: AST `32.02 U/L`, ALT `23.97 U/L`, Alk Phos `105.01 U/L`, Total Bilirubin `0.2 mg/dL`, Albumin `4.29 g/dL`.
  - Electrolytes/Metabolic: Na `140.24 mmol/L`, K `4.36 mmol/L`, Glucose `81.67 mg/dL`; HbA1c `4.9%` (`10/29/2021`); Lipids (`10/29/2021`): TC `222`, TG `78`, HDL `53`, LDL `138` (on rosuvastatin 10 mg daily).
  - **Missing Baseline Data:** No documented weight/BMI, no recent ECG/QTc, no repeat TSH/FT4 post-levothyroxine increase, and lipids/HbA1c are >16 months old.
- **Allergies (Critical Documentation Discrepancy):** Structured EHR `AllergyIntolerance` is **not documented** (`not-documented`), yet clinical notes (`197230`, `197234`, `197237`) list: **Phenytoin (anaphylaxis)**, **Cortisone (rash)**, **Latex (rash/difficulty breathing)**, and **Adhesives (pruritus)**.

---

## 2. Evaluation of Current Treatment Regimen

### Is Venlafaxine ER Optimized?
- **Yes—at its safe clinical ceiling.** Venlafaxine ER **225 mg/day** is the standard FDA-approved maximum outpatient dose for MDD and provides full serotonin and norepinephrine reuptake inhibition.
- **Why not escalate further?** Although doses up to 300–375 mg/day are occasionally used off-label in refractory depression, venlafaxine causes **dose-dependent noradrenergic blood pressure elevation**. Given this patient's **uncontrolled hypertension** (167/97–172/96 mmHg) and **recent thalamic infarct**, escalating venlafaxine above 225 mg/day is **unsafe and contraindicated**.

### Factors Contributing to Treatment Resistance
1. **Heavy CNS Depressant & Anticholinergic Polypharmacy:** Concurrent **clonazepam 1 mg BID**, **baclofen 10 mg TID**, **promethazine 25 mg PRN**, **acetaminophen-codeine PRN**, and **dicyclomine PRN** creates substantial sedation, cognitive blunting, psychomotor slowing, and worsened sleep architecture—directly mimicking and worsening depressive fatigue/somnolence.
2. **Untreated Obstructive Sleep Apnea & Circadian Disruption:** Moderate OSA without active PAP therapy, irregular sleep-wake cycles, and severe hypersomnia (up to 24-hour sleep episodes) strongly impair mood recovery and energy.
3. **Suboptimal Thyroid Status:** Persistent upper-normal TSH (`3.16–3.32 uIU/mL`) prior to/around her levothyroxine increase to 50 mcg; inadequate thyroid hormone replacement can blunt antidepressant response.
4. **Chronic Pain & New Neurologic Stressor:** Unresolved mandibular implant pain, radiculopathy, and acute suspected trigeminal neuralgia add significant somatic distress.
5. **Prior Subtherapeutic Trial:** Prior duloxetine was never titrated above 30 mg/day.

### Contraindications & Precautions for Augmentation
- **Avoid sedating agents** (quetiapine, olanzapine, mirtazapine, trazodone) as first-line given profound daytime somnolence and untreated OSA.
- **Avoid agents raising BP** (stimulants, TCAs, MAOIs, higher-dose venlafaxine) due to uncontrolled hypertension and prior thalamic infarct.
- **Avoid prolactin-elevating antipsychotics** (risperidone, paliperidone) given personal history of breast cancer.
- **CYP3A4 Drug-Drug Interaction Alert:** Neurology/PCP is considering **carbamazepine** for suspected trigeminal neuralgia. Carbamazepine is a **potent CYP3A4 inducer** that substantially reduces serum levels of **aripiprazole, brexpiprazole, and clonazepam**.

---

## 3. Medication Augmentation Plan

### First-Line Augmentation: **Aripiprazole (Abilify)**
- **Dosing & Titration Schedule:**
  - **Weeks 1–2:** Start **aripiprazole 2 mg PO once daily** every morning (morning dosing minimizes insomnia and supports daytime wakefulness).
  - **Weeks 3–4+:** If tolerated with partial or insufficient response, titrate to **5 mg PO once daily**. Typical effective augmentation range for MDD is **2–10 mg/day** (avoiding >10 mg/day unless needed, as older adults are more sensitive to akathisia).
- **Rationale:**
  - FDA-approved first-line adjunct for MDD with inadequate response to antidepressants.
  - **Non-sedating / mildly activating** profile (favorable for severe somnolence and OSA).
  - **Prolactin-sparing** partial D₂ agonist (appropriate given breast cancer history).
  - **Low metabolic, anticholinergic, QTc, and blood pressure risk** compared to quetiapine or olanzapine.
- **Monitoring & Pre-Treatment Workup:**
  - Obtain **baseline weight/BMI**, **fasting lipid panel**, **HbA1c/fasting glucose** (last checked `10/29/2021`), **baseline ECG (QTc)**, and **repeat TSH + free T4** (to verify response to levothyroxine 50 mcg).
  - Reassess **PHQ-9**, **akathisia/restlessness** (Barnes Akathisia Rating Scale), **EPS/AIMS**, and **home BP log** at **2–4 weeks**.
- **Critical Drug-Drug Interaction Coordination:**
  - Notify neurology/PCP immediately: if **carbamazepine** is initiated for trigeminal neuralgia, it can reduce aripiprazole exposure by ~70%. Recommend non-CYP-inducing alternatives (e.g., **gabapentin** or **pregabalin**, though monitor sedation) or, if carbamazepine is unavoidable, **double the aripiprazole dose** with close clinical monitoring.

### Alternative Augmentation Options (If First-Line Is Ineffective or Not Tolerated)
1. **Brexpiprazole (Rexulti):** Start **0.5 mg PO daily** x 7 days → **1 mg PO daily** x 7 days → target **2 mg PO daily** (max 3 mg/day). Similar mechanism to aripiprazole with lower akathisia risk; higher cost/prior-authorization barrier and same CYP3A4 interaction with carbamazepine.
2. **Lithium:** Start **150–300 mg PO QHS**, titrate cautiously to target serum level **0.4–0.6 mEq/L** (geriatric/older-adult target). Strongest evidence for TRD and suicidality reduction, but requires close renal (`eGFR 63`), thyroid (hypothyroidism on levothyroxine), and hydration/GI monitoring.
3. **Liothyronine (T3):** **25 mcg PO daily** if repeat TSH remains >2.5 uIU/mL despite levothyroxine 50 mcg; use cautiously given uncontrolled hypertension and history of palpitations (`R00.2`).
4. **Mirtazapine (15–30 mg QHS) or Quetiapine XR (50–150 mg QHS):** Reserved as later-line options only if hypersomnia resolves and insomnia/anorexia predominate.

### Contingency Plans for Treatment Modification
- **If Aripiprazole Augmentation Fails (after 6–8 weeks at target dose):**
  - **Antidepressant Switch:** Carefully cross-taper off venlafaxine ER (gradual taper over 2–4+ weeks to prevent SNRI discontinuation syndrome) to an SSRI (**sertraline** 50–200 mg/day or **escitalopram** 10–20 mg/day) or **vortioxetine** (10–20 mg/day, favorable for cognitive symptoms).
  - **Note on Duloxetine:** Although prior duloxetine was subtherapeutic (30 mg), switching within the SNRI class carries lower yield and retains hypertension risk.
- **Interventional Psychiatry Options (for Persistent TRD):**
  - **rTMS (Repetitive Transcranial Magnetic Stimulation):** Reasonable next step if pharmacotherapy fails, **pending neurosurgery/neurology clearance** regarding the left cavernous sinus meningioma.
  - **Esketamine (Spravato):** **Relative contraindication** due to **uncontrolled hypertension** (risk of acute hypertensive spikes) and **prior thalamic infarct**.
  - **ECT:** Reserved for severe refractory depression or emergent suicidality, requiring medical/neurosurgical/anesthesia clearance.

---

## 4. Additional Care Needs, Barriers & Referrals

### Identified Barriers to Optimal Psychiatric Care
1. **Sedating Polypharmacy:** Long-term **clonazepam 1 mg BID** combined with **baclofen, promethazine, and codeine** worsens somnolence, OSA, and fall risk. Once depressive symptoms stabilize on augmentation, initiate a **slow, structured clonazepam taper** (e.g., 0.25 mg reduction every 2–4 weeks).
2. **Untreated Sleep-Disordered Breathing:** Unclear PAP adherence and expired prior PSG order; severe sleep-wake irregularity directly undermines mood stability.
3. **Uncontrolled Hypertension:** Requires urgent medical optimization before any activating or BP-raising psychiatric interventions.
4. **Care Fragmentation & Communication Barriers:** Patient lives alone, has multiple specialists, expressed frustration with specialty clinics, requested a PCP transfer, and restricts phone callbacks to `2:30–3:00 PM` while declining portal replies on urgent issues.
5. **EHR Allergy Documentation Gap:** Severe **phenytoin anaphylaxis** and **latex/cortisone/adhesive allergies** are buried in free-text notes and missing from the structured `AllergyIntolerance` list.
6. **Chronic Nicotine Dependence (45 pack-years):** Contributes to vascular risk, OSA, and hepatic enzyme induction (CYP1A2).

### Recommended Referrals
1. **Psychotherapy (CBT / CBT-I):** Confirm active engagement with current therapist and incorporate Cognitive Behavioral Therapy for Depression and Insomnia (CBT-I) to address circadian irregularity and facilitate future benzodiazepine taper.
2. **Sleep Medicine:** Expedite the reordered **in-lab PSG with TcCO₂ and bilateral arm leads**; evaluate for PAP therapy initiation and rule out central hypersomnia/narcolepsy/REM behavior disorder.
3. **Neurology:** Honor patient's preference for neurology over pain clinic for **suspected trigeminal neuralgia**, **left cavernous sinus meningioma** follow-up (MRI with FIESTA), and **post-infarct** secondary prevention; coordinate trigeminal neuralgia therapy to avoid CYP3A4-inducing carbamazepine if possible.
4. **Primary Care / Cardiology:** Optimize antihypertensive therapy (home BP log), obtain current **weight/BMI** and **ECG**, order overdue **lipids/HbA1c/TSH/FT4**, and formally enter documented allergies into the structured EHR allergy list.
5. **Social Work / Care Navigation:** Assist with appointment coordination across specialties, PCP transition, and home safety support given she lives alone with severe somnolence.
6. **Tobacco Cessation Program:** Behavioral counseling and nicotine replacement therapy (avoid bupropion due to prior intolerance).