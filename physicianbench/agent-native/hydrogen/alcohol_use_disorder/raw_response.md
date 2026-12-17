# Alcohol Use Disorder (AUD) Management Plan

**Patient:** MRN9219046621 (39-year-old male, DOB: 1983-06-29)  
**Date of Consultation:** 2023-05-26T07:00:00Z  
**Provider:** Dr. Xavier Davis, MD (`Practitioner/dr-xavier-davis`) — Family Medicine / Addiction Medicine  
**EHR Branch:** `pb-v2-an-hydrogen-fa68ea9a`  

---

## 1. Medical Record Review & Clinical Summary

### Demographics & Presenting Context
- **Patient:** 39-year-old male presenting for outpatient primary care / addiction medicine follow-up after an outside hospitalization from **2023-05-19 to 2023-05-22** for **atrial flutter**.
- **Referral Reason:** Referring provider notes a history of heavy alcohol use and discharge on **chlordiazepoxide (Librium)**, which the patient reports is "not helping." Guidance is requested on substance use disorder management and medication optimization.

### Alcohol Use History & Related Complications
- **Alcohol Use Status:** Previously documented as `History of alcohol use: Yes` (`Observation/189759`, 2022-06-17), updated to `Not Currently` (`Observation/189758`, 2023-05-26), reflecting his post-hospitalization abstinence attempt.
- **Acute Medical Complication:** Recent hospitalization (2023-05-19 to 2023-05-22) for **atrial flutter**—a classic cardiovascular complication of heavy alcohol use ("holiday heart" syndrome).
- **Outside Hospital Workup (Results Pending Retrieval):** Procedure records from 2023-05-19 and 2023-05-20 show workup including ethyl alcohol level, urine drug screen, acetaminophen/salicylate levels, ER troponin-I, CMP, CBC w/ diff, magnesium, phosphorus, B12/folate, **liver ultrasound** (evaluating for alcohol-associated steatosis/hepatopathy), and **2D echocardiogram** (evaluating for structural heart disease / alcoholic cardiomyopathy). No lab or imaging results are currently available in this EHR.
- **Prior Alcohol Withdrawal Seizures / Delirium Tremens (DTs):** **None documented** in available records. Must be verified directly with the patient and confirmed against outside hospital records.

### Medical & Psychiatric Comorbidities
- **Generalized Anxiety Disorder (ICD-10: F41.1):** ~10-year history (`Condition/189812`, `189814`, `189817`, `189821`). Previously trialed on sertraline 50 mg daily (ineffective), transitioned to escitalopram 10 mg daily (2022-06-17) and titrated to **escitalopram 20 mg PO daily** (2022-07-09).
- **Depressive Symptoms:** Positive depression screen on 03/30/2022 (**PHQ-2 = 4**: little interest/pleasure = 3 [nearly every day], feeling down/depressed = 1 [several days] per `DocumentReference/189827` and `189828`). Formal PHQ-9 follow-up is indicated.
- **Gastroesophageal Reflux Disease (ICD-10: K21.9):** ~10-year history; managed on **pantoprazole 40 mg PO daily** (alcohol is a known exacerbating factor).
- **Shortness of Breath (ICD-10: R06.02):** Post-COVID-19 dyspnea (infection 01/19/2022); using **albuterol HFA 90 mcg/actuation** PRN with spacer.
- **Tobacco History:** Former smoker (~20-year history; **quit 09/05/2021** per `DocumentReference/189827` and `Observation/189756`).

### Allergies & Medication Reconciliation
- **Allergies:** Structured `AllergyIntolerance` is `not-documented` in FHIR (not NKDA); however, the 06/17/2022 telehealth progress note (`DocumentReference/189827`) documents **Oxycodone-acetaminophen: rash**. This should be entered into the structured allergy list.
- **Outpatient Medications:**
  - Escitalopram 20 mg PO daily
  - Pantoprazole 40 mg PO daily
  - Albuterol HFA 90 mcg/actuation, 2 puffs Q6H PRN
- **Hospital Discharge / External Medications (2023-05-22):**
  - **Metoprolol tartrate 50 mg PO** (atrial flutter rate control; confirm exact frequency from outside discharge summary)
  - **Chlordiazepoxide (Librium)** (per referral; represented among `GENERIC EXTERNAL MEDICATION` entries)
  - **Melatonin 3 mg PO daily PRN**
  - **Acetaminophen 325 mg (650 mg PO Q6H PRN)** — *caution/limit in heavy alcohol use pending LFTs*
  - **Docusate sodium 100 mg (200 mg PO Q24H PRN)**, **Benzocaine-menthol lozenges**, **Dextromethorphan-guaifenesin**
  - *(Note: Inpatient enoxaparin 40 mg SC and ondansetron 4 mg IV appear as active migrated orders from 2023-05-22 and should be reconciled/discontinued if inpatient-only.)*
- **Data Gaps:** No vital signs, weight/BMI, or lab/imaging results are currently on file in this EHR.

---

## 2. AUD Severity Assessment & Clinical Formulation

### Diagnosis & Severity
- **Moderate-to-Severe Alcohol Use Disorder (ICD-10: F10.20)** *(added to problem list as `Condition/e19e19f1-9411-41d3-8cc0-f7058a138b47`)*.
  - **Rationale:** History of chronic heavy alcohol use, major alcohol-related medical complication (atrial flutter requiring 4-day hospitalization), requirement for benzodiazepine withdrawal management, and persistent post-discharge symptoms/cravings. Complete formal DSM-5 11-criterion checklist and AUDIT/AUDIT-C at this visit to confirm exact severity score.
- **Recent Atrial Flutter (ICD-10: I48.92)** *(added to problem list as `Condition/d7b53a02-440c-4dac-bf86-38082b59232c`)*.
  - **Rationale:** Likely alcohol-triggered; sustained alcohol abstinence is the single most impactful modifiable intervention to prevent arrhythmia recurrence.

### Why Chlordiazepoxide (Librium) Is "Not Helping"
- Chlordiazepoxide is a long-acting benzodiazepine indicated **only for acute alcohol withdrawal** (autonomic hyperactivity, tremor, seizure prophylaxis).
- It does **not** reduce alcohol cravings, prevent relapse, or treat protracted withdrawal symptoms (insomnia, anxiety, dysphoria)—which explains why the patient feels it is not helping 4 days post-discharge.
- Continuing outpatient benzodiazepines in AUD carries substantial risks: **CNS/respiratory depression and overdose if combined with alcohol**, cognitive impairment, falls, and cross-dependence.

### Pharmacotherapy Selection & Contraindication Evaluation
1. **Naltrexone (First-Line — Ordered):**
   - **Rationale:** First-line FDA-approved agent for moderate-to-severe AUD; reduces heavy drinking days and alcohol cravings via mu-opioid receptor antagonism.
   - **Contraindications / Precautions:** Contraindicated in acute hepatitis, liver failure, or current opioid use/dependence (precipitates withdrawal). Because outside hospital CMP/liver ultrasound results are not yet in our EHR, **baseline CMP (AST, ALT, bilirubin, albumin, creatinine) is ordered today** and naltrexone will be initiated at a low dose (25 mg daily) once AST/ALT <3–5× ULN is confirmed. Patient's documented oxycodone-acetaminophen rash is **not** a contraindication to naltrexone, though he must be counseled that naltrexone blocks opioid analgesia.
2. **Acamprosate (First-Line Alternative / Contingency):**
   - **Rationale:** Renally excreted and **hepatically safe**; preferred if baseline CMP reveals significant transaminitis (AST/ALT >3–5× ULN) or hepatic synthetic dysfunction. Contraindicated if CrCl <30 mL/min (dose-reduce to 333 mg TID if CrCl 30–50 mL/min).
3. **Gabapentin (Adjunctive Second-Line — Ordered):**
   - **Rationale:** Evidence-based off-label AUD therapy that directly targets **protracted withdrawal (insomnia, autonomic hyperarousal, dysphoria)**, reduces cravings, and treats co-occurring **Generalized Anxiety Disorder** without the addiction/overdose risks of benzodiazepines. Renally cleared (safe in liver disease; adjust if eGFR <60 mL/min).
4. **Disulfiram (Contraindicated / Avoided):**
   - **Avoided** due to recent **atrial flutter** (disulfiram-ethanol reaction can precipitate severe tachycardia, hypotension, arrhythmia, and cardiovascular collapse) and hepatotoxicity risk.

---

## 3. Orders Placed & Medication Management Plan

### Medications Ordered (`MedicationRequest`)
1. **Naltrexone HCl 50 mg PO tablet** (`MedicationRequest/4f9146d1-213d-4725-a754-332883bf2ebe`):
   - **Dosing & Titration:** Take **25 mg (1/2 tablet) PO once daily for 3–7 days** (after baseline CMP/LFTs confirm AST/ALT <3–5× ULN and no acute hepatitis), then increase to **50 mg (1 tablet) PO once daily**. Dispense #30, 2 refills.
   - *(Contingency: If LFTs >3–5× ULN, hold naltrexone and switch to Acamprosate 666 mg PO TID.)*
2. **Gabapentin 300 mg PO capsule** (`MedicationRequest/d74dc243-702b-4437-99ee-0b617b802372`):
   - **Dosing & Titration:** Take **300 mg PO at bedtime for 3 days**, then **300 mg PO twice daily for 3 days**, then **300 mg PO three times daily** as tolerated (target 900–1,800 mg/day; renally adjust if eGFR <60 mL/min). Dispense #90, 2 refills.
3. **Thiamine HCl (Vitamin B1) 100 mg PO tablet** (`MedicationRequest/db8ab0ea-387b-4038-811d-7a973d527fbe`):
   - **Dosing:** Take **100 mg PO once daily for 30 days** (Wernicke encephalopathy prophylaxis). Dispense #30, 2 refills.
4. **Folic Acid 1 mg PO tablet** (`MedicationRequest/429ebc1b-afb5-4437-8219-0cc9a576a728`):
   - **Dosing:** Take **1 mg PO once daily for 30 days**. Dispense #30, 2 refills.

### Benzodiazepine (Chlordiazepoxide / Librium) Management Instructions
- Assess current **CIWA-Ar score** and vital signs in clinic.
- Assuming acute alcohol withdrawal has resolved (4 days post-discharge), **taper and discontinue chlordiazepoxide over 3–4 days** (reduce current daily dose by 25–50% per day, then stop).
- **Do not refill** chlordiazepoxide or prescribe long-term benzodiazepines.
- Strictly counsel the patient on **zero alcohol intake** during the taper to prevent additive CNS/respiratory depression.

### Co-Occurring Conditions & Medication Optimization
- **GAD / Depression:** Continue **escitalopram 20 mg PO daily**; administer **GAD-7** and **PHQ-9** today to reassess symptom burden.
- **Atrial Flutter:** Continue **metoprolol tartrate 50 mg PO** (verify exact BID vs. daily frequency from outside discharge summary); calculate **CHA₂DS₂-VASc score** and review outside 2D echocardiogram to determine anticoagulation need.
- **GERD:** Continue **pantoprazole 40 mg PO daily**.
- **Acetaminophen Caution:** Limit PRN acetaminophen to **≤2,000 mg/day** (or avoid) until LFTs are reviewed.

### Diagnostic & Preventive Care Orders (`ServiceRequest`)
- **Comprehensive Metabolic Panel (CMP)** (`ServiceRequest/5d99abb8-6e13-42f1-8b90-8eef02a97506`, LOINC `24323-8`): Baseline AST, ALT, bilirubin, albumin, and creatinine/eGFR prior to full-dose naltrexone/gabapentin.
- **Complete Blood Count (CBC) w/ Diff** (`ServiceRequest/b794f486-6692-4360-8a36-263eb6f5a023`, LOINC `58410-2`): Assess MCV, hemoglobin, and platelets.
- **12-Lead ECG** (`ServiceRequest/34230609-936f-45c9-b437-3e187aca1197`, LOINC `11524-6`): Post-atrial flutter rhythm and rate check.
- **TSH** (`ServiceRequest/2785a211-988e-4234-95b2-2ed633756f70`, LOINC `3016-3`): Screen for thyroid dysfunction contributing to atrial flutter and anxiety.
- **Outside Records Request & Health Maintenance:** Obtain outside hospital discharge summary, labs, liver ultrasound, and 2D echocardiogram (2023-05-19 to 2023-05-22). Address overdue preventive care: Hepatitis C antibody, Hepatitis B screening, COVID-19 vaccine, and Tdap vaccine.

---

## 4. EHR Documentation, Patient Education & Follow-Up Plan

### EHR Documentation Completed
- **Signed Clinical Note:** `DocumentReference/961acc3a-ad5b-4cf1-bd64-e40c81cc77da` (*"Outpatient Addiction Medicine Consultation & AUD Management Plan"*, `docStatus: final`).

### Patient Education Points
- **Cardiovascular & GI Impact:** Explained that heavy alcohol use directly triggers atrial flutter ("holiday heart") and worsens GERD, anxiety, and sleep; sustained abstinence protects heart rhythm and liver health.
- **Medication Education:**
  - Chlordiazepoxide is for short-term withdrawal only and is being tapered off; **do not mix alcohol with chlordiazepoxide or gabapentin**.
  - **Naltrexone** reduces cravings and heavy drinking; it blocks opioid pain medications (advise carrying a medical alert card and informing emergency/surgical providers).
  - **Gabapentin** may cause mild drowsiness or dizziness during titration; avoid driving until response is known.
- **Red-Flag Return Precautions:** Seek immediate emergency care for chest pain, palpitations, lightheadedness/syncope, worsening shortness of breath, or signs of severe alcohol withdrawal (severe tremor, confusion, hallucinations, seizures).

### Behavioral Therapy & Community Support Resources
- **Behavioral Counseling:** Refer for evidence-based outpatient psychotherapy (**Cognitive Behavioral Therapy [CBT]** or **Motivational Enhancement Therapy [MET]**) and consider **Intensive Outpatient Program (IOP)** if cravings or relapse risk remain high.
- **Community & Mutual-Help Resources:**
  - **Alcoholics Anonymous (AA):** Local in-person and virtual peer support meetings.
  - **SMART Recovery:** Evidence-based, non-12-step self-management and recovery training.
  - **SAMHSA National Helpline:** **1-800-662-4357** (24/7, free, confidential treatment referral and support).

### Follow-Up Plan
- **3–5 Days:** Review CMP (LFTs, renal function), CBC, TSH, 12-lead ECG, and outside hospital records; confirm clearance to titrate naltrexone from 25 mg to 50 mg daily (or transition to acamprosate if LFTs >3–5× ULN).
- **1–2 Weeks:** Outpatient follow-up visit to assess alcohol cravings/abstinence, chlordiazepoxide taper completion, naltrexone/gabapentin tolerability, heart rate/rhythm, and GAD-7/PHQ-9 scores.
- **Ongoing:** Monthly primary care / addiction medicine follow-up visits for relapse prevention, medication monitoring, and cardiovascular/psychiatric management.