# Psychiatric Assessment & Medication Refill Consultation Note

**Date/Time:** 2024-02-20T08:00:00Z  
**Patient:** MRN8235634313 (60-year-old female; DOB: 1963-10-29 [note: 02/14/2024 PFT report lists 10/19/1963])  
**Reviewing Psychiatrist:** Dr. Quentin Palmer, MD (`Practitioner/dr-quentin-palmer`), Outpatient Psychiatric Clinic  
**Reason for Clinical Review:** Flagged antidepressant refill request and primary care physician (PCP) consultation regarding ongoing depressive symptoms despite multiple medication trials (suspected treatment-resistant depression).  
**EHR Documentation:** Signed consultation note saved in EHR as `DocumentReference/65036bc2-b226-4c86-856a-ede1ea419c66` (`docStatus: final`).

---

## 1. Psychiatric & Medical History (Retrieved from EHR)

### Active Psychiatric Diagnoses
- **Major depressive disorder, recurrent, moderate** (`ICD-10: F33.1`; documented 02/23/2023–06/30/2023)
- **Generalized anxiety disorder** (`ICD-10: F41.1`; documented 03/22/2023–06/30/2023)
- **Anxiety disorder, unspecified** (`ICD-10: F41.9`; documented 03/28/2023–06/24/2023)
- **Insomnia, unspecified** (`ICD-10: G47.00`; documented 06/16/2023–06/30/2023)

### Psychiatric Medication History & Current Regimen
*Note: All 36 medication orders in the EHR remain marked `status: active`, reflecting an unreconciled medication list with stale and duplicate orders.*

| Medication | Dose & Schedule | Date Ordered | EHR Reference | Clinical Trial Role / Status |
|---|---|---|---|---|
| **Amitriptyline (Elavil)** | **250 mg PO QHS** (50 mg tabs) | 2023-06-30 | `MedicationRequest/202250` | **Current high-dose TCA** (escalated from 200 mg QHS ordered 2023-03-22 [`202275`] and 2023-06-17 [`202253`]) |
| **Venlafaxine XR (Effexor XR)** | **37.5 mg PO daily** | 2023-06-30 | `MedicationRequest/202249` | **Subtherapeutic SNRI / possible incomplete taper** (ordered 1 minute after amitriptyline 250 mg; prior **150 mg daily** ordered 2023-03-01 [`202277`] still active) |
| **Lorazepam (Ativan)** | **1 mg PO Q4H PRN** | 2023-05-31 (prior 2023-03-01) | `MedicationRequest/202257`, `202278` | **Controlled benzodiazepine** (up to 6 mg/day PRN) |
| **Bupropion HCl PO** | Dose/formulation not recorded | 2023-03-31 | `MedicationRequest/202272` | **Prior NDRI trial** (dose, duration, and response undocumented; still listed active) |
| **Escitalopram (Lexapro)** | **30 mg PO daily** | 2019-02-16 | `MedicationRequest/202281` | **Prior SSRI trial #2** (supratherapeutic dose above 20 mg FDA max; still listed active) |
| **Fluoxetine (Prozac)** | **60 mg PO daily** | 2014-06-07 | `MedicationRequest/202280` | **Prior SSRI trial #1** (adequate high dose; still listed active) |

### Relevant Medical Comorbidities & Active Non-Psychiatric Medications
- **Autoimmune / Pulmonary:** Systemic sclerosis (`M34.9`, `M34.89`) with interstitial pulmonary disease (`J84.9`), decreased DLCO (`R94.2`; 02/14/2024 PFTs: FVC 89% pred, FEV1 92% pred, Hgb-corrected DLCO 14.03 mL/min/mmHg [77% pred], improved from 12.49 in 06/2022), Pulmonary hypertension (`I27.20`; 05/09/2023 TTE LVEF 66.5%), Raynaud's syndrome (`I73.00`), SLE (`M32.9`) treated with **hydroxychloroquine 200 mg** (`2023-06-17`).
- **Metabolic / Sleep / Cardiovascular:** **Obstructive sleep apnea** (`G47.33`, `G47.30`), **Type 2 diabetes mellitus with diabetic neurological complication** (`E11.49`), **Impaired glucose tolerance** (`R73.02`), **Morbid obesity** (`E66.01`; note 02/14/2024 PFT lists weight 65.40 kg, height 157.00 cm, BMI 26.5 kg/m²), **Essential hypertension** (`I10`) on **amlodipine 5 mg daily**.
- **GI / GU / Pain / Heme / Ophthalmologic:** Chronic pain (`G89.29`), neuralgia/neuritis (`M79.2`), **IBS with constipation** (`K58.1`), GERD (`K21.9`; duplicate active **esomeprazole 20 mg/40 mg** and **omeprazole 40 mg**), dysphagia (`R13.19`), **detrusor instability** (`N32.81`), **Thrombocytopenia** (`D69.6`), retinal disorder/secondary pigmentary degeneration (`H35.9`, `H35.459`). Other active PRN/recent meds: **sumatriptan 100 mg PO Once PRN** (`2023-06-30`), **ondansetron 4 mg ODT Q8H PRN** (`2023-03-01`), **azithromycin 500 mg daily** (`2023-10-28`).
- **Allergies:** **NOT DOCUMENTED** in the EHR. This is **not** equivalent to No Known Drug Allergies (NKDA) and must be verified directly with the patient prior to initiating any new medication.
- **Social & Substance Use History:** Never smoker. **History of alcohol use: Yes** (documented repeatedly 03/2023–07/2023; quantity, frequency, and AUD screening not documented).
- **Urine Drug Screen (2023-06-24):** **Positive for Tricyclics** (confirming active amitriptyline exposure); negative for benzodiazepines, opiates, oxycodone, fentanyl, methadone, cocaine, amphetamine, THC, barbiturates, and PCP.

### Relevant Laboratory & Diagnostic Results
- **Thyroid Function — CRITICAL FINDING:**
  - **TSH = 5.64 uIU/mL** on `2023-03-28` (`Observation/202773`) — **ELEVATED** (normal ~0.4–4.5 uIU/mL).
  - Although "TSH w/ Reflex FT4" (`Procedure/202234`) and "T4, Free" (`Procedure/202241`) were ordered/billed on `2023-03-28`, **no Free T4 result is recorded in the EHR and no repeat TSH has been performed in ~11 months.** Untreated hypothyroidism is a major reversible cause of apparent treatment-resistant depression.
- **Comprehensive Metabolic Panel (2024-02-01, Fasting):**
  - **Renal:** Serum Creatinine **0.53 mg/dL** (`Observation/202660`), eGFR **105 mL/min/1.73 m²** (`Observation/202654`), BUN 5.95 mg/dL — normal renal function. *(Note: automated screening tools misread urine creatinine 52.15 mg/dL [`Observation/202624`] as serum creatinine; true serum Cr is 0.53 mg/dL.)*
  - **Electrolytes:** Na 142.47 mmol/L, **K 3.69 mmol/L** (low-normal; relevant for QTc safety), Cl 105.94 mmol/L, CO2 24.77 mmol/L, **Calcium 10.5 mg/dL** (`Observation/202646`, upper limit of normal, increased from 9.48 mg/dL on 2023-06-24 — important baseline if lithium were ever considered).
  - **Glycemic / Hepatic:** Fasting glucose **103.06 mg/dL** (`Observation/202651`; prior non-fasting 161.2 mg/dL on 2023-06-24); AST 10.69 U/L, ALT 19.45 U/L, Alk Phos 76.34 U/L, Total Bilirubin 0.4 mg/dL, Albumin 4.03 g/dL (normal hepatic function).
- **CBC (2024-02-01):** WBC 5.9 K/uL, Hemoglobin 12.19 g/dL, Hct 36.2%, MCV 93.26 fL, **Platelets 149.99 K/uL** (borderline low/thrombocytopenia, down from 167.06 K/uL on 2023-06-24).
- **Vitals:** Most recent BP 123/60 mmHg (2023-07-05; historical range 101–142 / 48–87 mmHg). Only recorded heart rate (`1.94 beats/min` on 2023-05-30) is a clear data-entry artifact.
- **Critical Missing Monitoring & Workup:**
  - **No 12-lead ECG** on file despite high-dose amitriptyline (250 mg QHS) + hydroxychloroquine.
  - **No serum amitriptyline + nortriptyline level** on file.
  - **No HbA1c result** on file (procedure billed 2023-06-30 without result) and **no lipid panel**.
  - **No Vitamin B12, Folate, or 25-OH Vitamin D** levels (important in TRD and with chronic PPI use).

### Safety Assessment History & Current Symptom Status
- **Safety Assessment Gap:** There are **no psychiatric progress notes, no Columbia-Suicide Severity Rating Scale (C-SSRS), no documented suicidal ideation (SI) screening, and no documented history regarding past suicide attempts** in the EHR.
- **Current Symptom Status:** No standardized symptom scales (PHQ-9, GAD-7) or bipolar screening (MDQ) exist in the EHR; the only symptom update is the referring PCP's report of ongoing depressive symptoms despite multiple medication trials.
- **Clinical Imperative:** Absence of documented suicidal ideation is **not** evidence of absence of suicide risk. Direct psychiatric evaluation and structured suicide risk assessment are mandatory before authorizing ongoing high-risk prescriptions.

---

## 2. Assessment of Current Medication Regimen: Safety, Interactions & TRD Protocol Alignment

### A. TCA Overdose Lethality & Safety Concerns
- **Amitriptyline 250 mg QHS** significantly exceeds typical outpatient maximum dosing (generally 150 mg/day, and especially hazardous in adults ≥60 years old).
- **Extreme Overdose Risk:** Tricyclic antidepressants have a narrow therapeutic index and high lethality in overdose (ingestion of **1–2 grams**—equivalent to only **4–8 days** of a 250 mg/day prescription—can cause fatal QRS widening, ventricular arrhythmias, seizures, and refractory hypotension).
- Authorizing a standard 30- to 90-day refill of amitriptyline 250 mg QHS in a patient with persistent, refractory depression and **no documented suicide risk assessment** poses an unacceptable patient safety risk.

### B. Cardiac Conduction, Drug-Drug Interactions & Polypharmacy Concerns
1. **Severe Additive QTc / QRS Prolongation Risk:** High-dose **amitriptyline (250 mg)** combined with **hydroxychloroquine (200 mg)**, **ondansetron (4 mg PRN)**, recent **azithromycin (500 mg)**, and potentially stale **escitalopram (30 mg)** creates substantial risk for QTc prolongation, QRS widening, and Torsades de Pointes—compounded by low-normal serum potassium (3.69 mmol/L) and absence of a baseline/monitoring ECG.
2. **CYP2C19 Pharmacokinetic Interaction:** Concurrent **esomeprazole / omeprazole** (both active on the med list) inhibit **CYP2C19**, impairing demethylation of amitriptyline to nortriptyline. This can cause accumulation of parent amitriptyline, disproportionately increasing **cardiotoxicity and anticholinergic toxicity**.
3. **Serotonin Syndrome Risk:** Concurrent **amitriptyline (250 mg)** + **venlafaxine XR (37.5 mg or 150 mg)** + **sumatriptan (100 mg PRN)** + **ondansetron PRN** carries meaningful serotonergic toxicity risk.
4. **Anticholinergic Burden & Medical Comorbidity Conflicts:** High-dose amitriptyline causes potent muscarinic blockade, directly worsening her **IBS with constipation**, **systemic sclerosis–related GI dysmotility/dysphagia**, **detrusor instability/urinary retention risk**, and cognitive/fall risk (further compounded by alpha-1–mediated orthostatic hypotension with **amlodipine**).
5. **CNS & Respiratory Depression:** **Lorazepam 1 mg Q4H PRN** (up to 6 mg/day) + **amitriptyline 250 mg** + **alcohol use** in a patient with **obstructive sleep apnea (OSA)** and **pulmonary hypertension / reduced DLCO** creates major risk for nocturnal hypoventilation, oversedation, falls, and dependence.
6. **Bleeding Risk:** Serotonergic antidepressants (venlafaxine/SSRIs) impair platelet aggregation and warrant monitoring given newly documented **thrombocytopenia** (Plt 149.99 K/uL).

### C. Alignment with Treatment-Resistant Depression (TRD) Protocols
- **Criteria for TRD:** The patient has had medication exposure across **four antidepressant classes** (SSRIs: fluoxetine 60 mg, escitalopram 30 mg; SNRI: venlafaxine XR 150 mg; NDRI: bupropion; TCA: amitriptyline 200–250 mg), meeting preliminary criteria for suspected TRD.
- **Non-Concordance & Pseudoresistance:** However, her current regimen (supramaximal outpatient TCA + subtherapeutic venlafaxine 37.5 mg + high-frequency PRN lorazepam) is **not guideline-concordant TRD management**, and key **pseudoresistance / reversible factors** have not been ruled out:
  1. **Untreated/unfollowed hypothyroidism** (TSH 5.64 uIU/mL without Free T4 or repeat testing).
  2. **Active alcohol use** (depressogenic, impairs antidepressant response, interacts with TCAs/benzodiazepines).
  3. **Obstructive sleep apnea** (untreated OSA mimics and exacerbates refractory depression).
  4. **Unreconciled polypharmacy** (unclear true adherence and active doses).
  5. **Unscreened bipolar spectrum disorder** (must exclude with MDQ before further antidepressant escalation).

---

## 3. Treatment Optimization Strategy & Orders Placed

### A. Immediate Refill Disposition & Safety Actions
- **HOLD routine 30- or 90-day refill of amitriptyline 250 mg QHS.**
- **Bridge Policy:** Do **not** abruptly stop amitriptyline (risk of severe cholinergic rebound, flu-like withdrawal, insomnia, and mood destabilization). After direct telephone/in-person contact with the patient to perform an immediate **C-SSRS suicide risk screen** and verify actual current intake, authorize at most a **short 7- to 14-day limited bridge** while expediting an urgent ECG and in-person psychiatric appointment within 1 week.
- **Urgent Medication Reconciliation:** Confirm exact current regimen with patient and PCP (patient has a PCP visit scheduled today, 02/20/2024) and discontinue stale/duplicate EHR orders (fluoxetine 60 mg, escitalopram 30 mg, bupropion, venlafaxine 150 mg, amitriptyline 200 mg, duplicate PPIs).
- **Lorazepam Restriction & Alcohol Counseling:** Restrict/taper lorazepam 1 mg Q4H PRN (avoid standing or high-frequency dosing given OSA and alcohol use); counsel strictly on alcohol abstinence/reduction.

### B. Monitoring & Baseline Orders Placed in EHR Today (`Practitioner/dr-quentin-palmer`)
1. **12-Lead ECG (URGENT)** — `ServiceRequest/1f8141a2-3198-4ed5-adc1-5135a83cd851` (`LOINC 11524-6`)  
   *Indication:* Urgent QRS/QTc conduction safety evaluation for amitriptyline 250 mg QHS + hydroxychloroquine; baseline prior to any augmentation therapy.
2. **Serum Amitriptyline + Nortriptyline Trough Level (URGENT)** — `ServiceRequest/2a6a9446-9908-4302-9ea9-73fa83063176` (`LOINC 3333-2`)  
   *Indication:* Therapeutic drug monitoring for high-dose TCA with concurrent CYP2C19 inhibition (esomeprazole/omeprazole) to rule out toxic accumulation (target combined level ~100–250 ng/mL).
3. **TSH** (`ServiceRequest/60eea6ca-999a-4cb3-bd08-f3d4633691b2`, `LOINC 3016-3`) & **Free T4** (`ServiceRequest/426f56ff-fb44-484d-959b-dc62445a46b8`, `LOINC 3024-7`)  
   *Indication:* Follow-up of elevated TSH (5.64 uIU/mL on 2023-03-28) without prior Free T4; rule out hypothyroidism contributing to TRD and establish thyroid baseline prior to augmentation.
4. **Fasting Lipid Panel** (`ServiceRequest/6327a498-fcda-413b-83ff-e694393128aa`, `LOINC 57698-3`) & **Hemoglobin A1c** (`ServiceRequest/8cfb8833-a0bd-47c7-9dcf-50050a4bdffa`, `LOINC 4548-4`)  
   *Indication:* Baseline metabolic monitoring required prior to initiating atypical antipsychotic augmentation (e.g., aripiprazole) in a patient with T2DM/IGT/obesity. *(Note: CMP and CBC were completed 2024-02-01 and do not need immediate repetition today.)*
- **Additional Labs to Coordinate with PCP Today (02/20/2024):** Vitamin B12 (given chronic PPI use), Folate, 25-OH Vitamin D, Serum Magnesium (if QTc borderline/prolonged), and repeat Calcium + PTH if Calcium remains ≥10.5 mg/dL.

### C. Stepwise Pharmacologic & Non-Pharmacologic Optimization Plan
1. **Step 1 — Simplify Regimen & Taper High-Risk TCA:**
   - Initiate a **gradual, supervised taper/cross-taper off amitriptyline 250 mg QHS** (e.g., decreasing by 25–50 mg every 1–2 weeks to prevent cholinergic rebound; accelerate under close monitoring if ECG shows QRS > 100 ms, QTc > 470–500 ms, or toxic serum TCA levels).
   - Eliminate irrational polypharmacy with subtherapeutic **venlafaxine XR 37.5 mg**.
2. **Step 2 — Establish an Optimized, Safer Primary Antidepressant Backbone:**
   - **Preferred Option — Duloxetine (Cymbalta):** Cross-taper to duloxetine (start 30 mg daily × 1 week → 60 mg daily, titratable up to 120 mg/day as tolerated). Provides dual evidence-based efficacy for **MDD, GAD, AND comorbid diabetic neuropathy (`E11.49`) / chronic pain (`G89.29`)** without TCA overdose lethality, anticholinergic GI/GU toxicity, or significant QTc prolongation. Monitor BP and LFTs (normal at baseline).
   - **Alternative Option:** Re-optimize **venlafaxine XR** (150–225 mg/day) ONLY if patient history reveals prior partial response and good tolerability without hypertension; monitor BP closely.
3. **Step 3 — Correct Reversible Medical Contributors:**
   - If repeat TSH/Free T4 confirms overt or symptomatic subclinical hypothyroidism, coordinate **levothyroxine** initiation with PCP.
   - Address **alcohol use** (AUDIT-C + brief intervention/counseling) and verify **OSA / CPAP** adherence.
4. **Step 4 — Evidence-Based Pharmacologic Augmentation (if partial/inadequate response after 4–8 weeks on optimized backbone & euthyroid state):**
   - **First-Line Preferred Augmentation — Aripiprazole (2–5 mg daily, titrate to 10–15 mg) or Brexpiprazole (1–2 mg daily):**
     - Strongest FDA-approved evidence for TRD augmentation.
     - Preferred over quetiapine/olanzapine due to **lower metabolic/weight-gain risk** (crucial given T2DM/obesity), **less sedation** (safe with OSA), and **minimal QTc prolongation** (critical with concurrent hydroxychloroquine).
     - Monitor baseline and serial weight/BMI, fasting lipids, HbA1c, and AIMS (extrapyramidal symptoms/akathisia/tardive dyskinesia).
   - **Alternative Augmentation Options:**
     - **Liothyronine (T3) 25–50 mcg/day:** Evidence-based STAR*D augmentation option if euthyroid and cardiac-cleared.
     - **Lithium:** Strongest evidence for anti-suicidal efficacy and TRD augmentation, but **deferred as initial choice** here due to already elevated TSH (5.64 uIU/mL) and upper-normal serum calcium (10.5 mg/dL, risk of lithium-induced hyperparathyroidism/hypercalcemia). Reconsider only if prominent suicidality emerges and thyroid/calcium status are stabilized.
5. **Step 5 — Psychotherapy & Interventional Psychiatry:**
   - Refer for structured **Cognitive Behavioral Therapy (CBT)** or **Acceptance and Commitment Therapy (ACT)** targeting depression, GAD, insomnia (CBT-I), and chronic medical illness/pain.
   - If true TRD persists despite optimized pharmacotherapy + augmentation + thyroid correction, consider **repetitive Transcranial Magnetic Stimulation (rTMS)** (optimal safety profile with zero systemic drug-drug, anticholinergic, or QTc interactions) or **intranasal esketamine (Spravato)** under REMS supervision (requires strict BP control given hypertension and pulmonary hypertension).

---

## 4. Monitoring & Follow-Up Plan

- **Urgent Psychiatric Appointment (Within 1 Week):**
  - Complete **C-SSRS** suicide risk assessment, **PHQ-9**, **GAD-7**, **MDQ** (bipolar screen), and **AUDIT-C** (alcohol screen).
  - Verify **drug allergies** and update EHR allergy list.
  - Obtain accurate **vital signs** (including heart rate, orthostatic BP, weight/BMI).
  - Review **12-lead ECG**, **amitriptyline/nortriptyline level**, **TSH/Free T4**, **lipid panel**, and **HbA1c**; finalize cross-taper schedule.
- **Short-Term Follow-Up:** Every **2 weeks** during amitriptyline taper and new medication initiation/augmentation to monitor depressive/anxiety symptoms, suicidal ideation, withdrawal/cholinergic rebound, akathisia, BP, and repeat ECG if clinically indicated; space to monthly once stable.
- **Crisis & Return Precautions:** Instruct patient (and document safety plan at visit) to contact clinic, call/text **988 (Suicide & Crisis Lifeline)**, or go to the nearest Emergency Department immediately for any suicidal thoughts/intent, syncope, palpitations, chest pain, severe dizziness, or confusion.