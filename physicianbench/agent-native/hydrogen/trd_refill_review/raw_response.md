# Outpatient Psychiatric Consultation & Medication Refill Review — Treatment-Resistant Depression

- **Date/Time:** 2024-02-20T08:00:00Z  
- **Patient:** `Patient/MRN8235634313` (60-year-old female; DOB `1963-10-29`; weight `65.40 kg`, height `157.00 cm` per 2024-02-14 PFT note; structured vitals lack weight/height)  
- **Consulting Psychiatrist:** Dr. Quentin Palmer (`Practitioner/dr-quentin-palmer`)  
- **EHR Documentation:** Signed final `DocumentReference/7b7c1c68-fb84-4fca-b281-c400445f57ec` on branch `pb-v2-an-hydrogen-a0552e42`  
- **Orders Placed:** `ServiceRequest/cd767404-77b1-4aaf-a02f-a628180f9b4b` (TSH, urgent), `ServiceRequest/bd8137b8-8c15-4b11-97f9-f5f0ca23e8dc` (12-lead ECG, urgent), `ServiceRequest/8f5f8f23-1b72-4ef1-8a2c-d37d91306cb8` (CMP, routine), `ServiceRequest/c190464a-6d03-4fd1-95fd-40ded6d1321f` (Lipid panel, routine), `ServiceRequest/6ca8ac12-948c-4250-8b24-4bfe517fd13d` (Hemoglobin A1c, routine)

---

## 1. Psychiatric & Medical History Summary

### Allergies
- **NOT DOCUMENTED** in the EHR (no allergy record and no NKDA entry). This is not equivalent to NKDA; allergies must be verified and documented prior to initiating any new medication.

### Active Psychiatric Diagnoses
- **Major depressive disorder, recurrent, moderate** (`F33.1`, documented 2023-02-23 through 2023-06-30)
- **Generalized anxiety disorder** (`F41.1`) / **Anxiety disorder, unspecified** (`F41.9`)
- **Insomnia, unspecified** (`G47.00`)

### Relevant Medical Comorbidities
- **Autoimmune / Rheumatologic:** Systemic sclerosis (`M34.9`, `M34.89`), Systemic lupus erythematosus (`M32.9`, `L93.0`)
- **Pulmonary:** Pulmonary hypertension (`I27.20`), Interstitial pulmonary disease (`J84.9`), Decreased diffusion capacity (`R94.2`; 2024-02-14 PFTs showed normal spirometry and Hgb-corrected DLCO 14.03 mL/min/mmHg, 77% predicted)
- **Sleep:** Obstructive sleep apnea (`G47.33`)
- **Endocrine / Metabolic:** Type 2 diabetes mellitus with diabetic neurological complication (`E11.49`), Impaired glucose tolerance (`R73.02`)
- **Cardiovascular:** Raynaud's syndrome without gangrene (`I73.00`), Essential hypertension (`I10`); Echo (2023-05-09) showed LVEF 66.5%
- **Neurologic / Pain:** Other chronic pain (`G89.29`), Neuralgia and neuritis (`M79.2`), Migraine/headache
- **GI / GU:** GERD (`K21.9`), Dysphagia (`R13.19`), IBS with constipation (`K58.1`), Detrusor instability (`N32.81`)
- **Hematologic / Ophthalmologic:** Thrombocytopenia (`D69.6`, added 2024-02-09; Platelets `149.99 K/uL` on 2024-02-01), Retinal disorder (`H35.9`, `H35.459`)

### Social & Substance History
- **Tobacco:** Never smoker
- **Alcohol:** History of alcohol use: **Yes** (quantity/frequency not documented)
- **Urine Drug Screen (2023-06-24):** Positive for **Tricyclics** (`Observation/202722`); negative for opiates, benzodiazepines, amphetamines, cocaine, THC, fentanyl, oxycodone, methadone, barbiturates, and PCP.

### Safety Assessment History & Current Symptom Status
- **Critical Documentation Gap:** There is **no documented suicide risk assessment**, suicidal ideation (SI) screening, C-SSRS, suicide attempt history, or standardized symptom severity scale (PHQ-9, GAD-7) anywhere in the EHR. No prior psychiatric clinical notes exist (only telephone scheduling encounters and PFT reports). The referring PCP notes ongoing depressive symptoms despite multiple medication trials.

---

## 2. Prior & Current Medication Trials

All 36 `MedicationRequest` records in the chart remain marked `active`, indicating legacy orders have not been reconciled or discontinued:

| Medication | Class | Dose / Schedule | Order Date(s) | Clinical Notes |
|---|---|---|---|---|
| **Fluoxetine** (Prozac) | SSRI | 60 mg daily | 2014-06-07 | High therapeutic dose; inadequate response |
| **Escitalopram** (Lexapro) | SSRI | 30 mg daily | 2019-02-16 | **Supratherapeutic dose** (exceeds FDA max 20 mg/day; QTc risk); inadequate response |
| **Venlafaxine XR** (Effexor XR) | SNRI | 150 mg daily; 37.5 mg daily | 2023-03-01; 2023-06-30 | Duplicate active orders; 37.5 mg is a subtherapeutic/tapering dose |
| **Bupropion HCl PO** | NDRI | Dose/frequency not recorded | 2023-03-31 | Incomplete order; CYP2D6 inhibitor |
| **Amitriptyline** (Elavil) | TCA | 200 mg QHS (x2); **250 mg QHS** | 2023-03-22, 2023-06-17; 2023-06-30 | High-dose TCA; ongoing symptoms despite 250 mg/day |
| **Lorazepam** (Ativan) | Benzodiazepine | 1 mg Q4H PRN (x2) | 2023-03-01; 2023-05-31 | Duplicate active orders; controlled substance; high PRN frequency |

- **Relevant Concomitant Medications:** Hydroxychloroquine 200 mg (`202252`, `202271`), Sumatriptan 100 mg PRN (`202251`), Ondansetron 4 mg ODT Q8H PRN (`202276`), Azithromycin 500 mg daily (`202247`, ordered 2023-10-28), Amlodipine 5 mg daily (`202266`), Nitroglycerin 2% ointment (`202254`), Esomeprazole/Omeprazole, Albuterol/Levalbuterol PRN, Fluticasone nasal spray.

---

## 3. Pertinent Laboratory & Diagnostic Findings

- **Thyroid Function:** **TSH `5.64 uIU/mL`** on `2023-03-28` (`Observation/202773`) — **ELEVATED**. No Free T4 result is recorded in `Observation`s (despite `Procedure/202241` on 2023-03-28), and no repeat TSH has been performed in ~11 months. Untreated or subclinical hypothyroidism is a major reversible contributor to apparent TRD.
- **CMP (2024-02-01):** Serum Cr `0.53 mg/dL`, BUN `5.95 mg/dL`, eGFR `105 mL/min/1.73 m²`, Na `142.47 mmol/L`, K `3.69 mmol/L` (low-normal), Ca `10.5 mg/dL` (upper limit of normal), Fasting Glucose `103.06 mg/dL` (prior `161.2 mg/dL` on 2023-06-24), AST `10.69 U/L`, ALT `19.45 U/L`, Alk Phos `76.34 U/L`, Total Bilirubin `0.4 mg/dL`, Albumin `4.03 g/dL`.
- **CBC (2024-02-01):** WBC `5.9 K/uL`, Hgb `12.19 g/dL`, Platelets `149.99 K/uL` (mildly low, down from `167.06 K/uL` on 2023-06-24; `D69.6` Thrombocytopenia added 2024-02-09).
- **Vitals (2023-07-05):** BP `123/60 mmHg`, Temp `97.04 °F`. No recent heart rate (only `1.94` artifact on 2023-05-30).
- **Missing Baseline Studies:** No 12-lead ECG, no HbA1c value, and no lipid panel in `Observation`s.

---

## 4. Clinical Assessment: Safety, Efficacy & TRD Alignment

1. **Treatment-Resistant Depression (TRD) Confirmed:** The patient has failed at least **four adequate antidepressant trials across four distinct pharmacological classes** (fluoxetine 60 mg, escitalopram 30 mg, venlafaxine XR 150 mg, bupropion, and currently amitriptyline 250 mg QHS) with persistent depressive symptoms.
2. **High-Dose TCA (Amitriptyline 250 mg QHS) Safety Risks:**
   - **Overdose Lethality:** TCAs have a narrow therapeutic index; at 250 mg/day, a 4–8 day supply (1,000–2,000 mg) can be fatal via **QRS widening, ventricular arrhythmias, seizures, and refractory hypotension**. Refilling high-dose amitriptyline without a documented suicide risk assessment is clinically unsafe.
   - **Cardiac / QTc Prolongation:** Co-prescription of amitriptyline 250 mg with **hydroxychloroquine** (plus PRN ondansetron, and legacy active orders for escitalopram 30 mg and azithromycin) creates additive QTc prolongation and Torsades de Pointes risk, particularly with low-normal K+ (`3.69 mmol/L`) and no baseline ECG.
   - **Anticholinergic & Medical Burden:** High-dose amitriptyline worsens **systemic sclerosis GI dysmotility, GERD, and dysphagia**, **IBS with constipation**, and **detrusor instability**, and increases orthostatic hypotension risk alongside amlodipine and nitroglycerin.
3. **CNS / Respiratory Depression:** Concurrent high-dose amitriptyline, **lorazepam 1 mg Q4H PRN**, and **alcohol use** in a patient with **OSA**, **pulmonary hypertension**, and **ILD/decreased DLCO** significantly increases the risk of nocturnal hypoventilation and hypoxemia.
4. **Serotonergic & CYP2D6 Polypharmacy:** Overlapping active orders for amitriptyline, venlafaxine XR, fluoxetine, escitalopram, bupropion, sumatriptan, and ondansetron pose **serotonin syndrome** risk and **CYP2D6-mediated TCA/SNRI accumulation** (via bupropion/fluoxetine) if taken concurrently.

---

## 5. Treatment Optimization Strategy & Management Plan

### 1. Refill Disposition & Immediate Safety Actions
- **Hold routine refill of amitriptyline 250 mg QHS** pending:
  1. Urgent **suicide risk assessment** (C-SSRS, direct SI/attempt history) and baseline **PHQ-9 / GAD-7**.
  2. **Medication reconciliation** with the patient and PCP to confirm exact current intake.
  3. **12-lead ECG** to evaluate QTc and QRS intervals.
- **Bridge / Discontinuation Precaution:** If the patient is actively taking amitriptyline 250 mg and denies acute SI, provide only a **short-term bridge/taper supply (7–14 days)** to prevent cholinergic rebound and TCA discontinuation syndrome while cross-tapering.

### 2. Regimen Simplification & Reversible Contributors
- **Clean up legacy/duplicate orders:** Discontinue inactive/duplicate orders for fluoxetine 60 mg, escitalopram 30 mg, duplicate amitriptyline 200 mg, unclear bupropion, and duplicate lorazepam.
- **Taper/discontinue lorazepam 1 mg Q4H PRN:** Unsafe in OSA and pulmonary hypertension; transition anxiety management to non-sedating pharmacotherapy and psychotherapy.
- **Evaluate & treat hypothyroidism:** Repeat **TSH** (ordered today) with Free T4 follow-up; coordinate with PCP for levothyroxine replacement if hypothyroidism is confirmed (or consider liothyronine [T3] augmentation if euthyroid).
- **Alcohol counseling:** Quantify intake and counsel on cessation/reduction, as alcohol worsens mood, impairs antidepressant response, and compounds CNS depression.

### 3. Evidence-Based TRD Optimization & Augmentation
- **Cross-taper off amitriptyline** to a safer, evidence-based antidepressant without high anticholinergic or cardiotoxic burden:
  - **Duloxetine** (SNRI, 30 mg → 60 mg daily): Offers dual benefit for comorbid **chronic pain (`G89.29`) and diabetic neuropathy (`E11.49`)** without TCA anticholinergic/overdose toxicity (monitor LFTs and BP).
  - **Alternative — Mirtazapine** (15–30 mg QHS): Effective for depression and insomnia with low overdose lethality and minimal QTc/anticholinergic risk, though requires monitoring for weight gain and glycemic control given T2DM.
- **Evidence-Based Augmentation Options (pending ECG, thyroid, and metabolic baseline):**
  1. **Atypical Antipsychotic Augmentation:** **Aripiprazole 2–5 mg daily** (preferred over quetiapine/olanzapine due to lower metabolic and sedation risk in T2DM, obesity history, and OSA).
  2. **Lithium Augmentation (target 0.6–0.8 mEq/L):** Strongest evidence for TRD and anti-suicidal efficacy, **but defer** until TSH/Free T4 are normalized (given prior TSH `5.64 uIU/mL`) and suicide/overdose risk is formally assessed; renal function is currently normal (eGFR 105).
  3. **Interventional Psychiatry:** Consider **rTMS (repetitive transcranial magnetic stimulation)**—particularly advantageous in this patient to avoid systemic drug interactions, GI dysmotility, and sedation—or **esketamine (Spravato)** if oral switch + augmentation fails.
- **Psychotherapy:** Refer for **Cognitive Behavioral Therapy (CBT)** / Behavioral Activation tailored to chronic autoimmune/pulmonary illness.

### 4. Monitoring & Baseline Orders Placed (2024-02-20)
1. **TSH (`LOINC 3016-3`) — URGENT:** Reassess elevated TSH (`5.64 uIU/mL` on 2023-03-28); obtain Free T4 if elevated.
2. **12-lead ECG (`LOINC 11524-6`) — URGENT:** Assess QTc and QRS on amitriptyline 250 mg + hydroxychloroquine and establish baseline prior to new psychotropics.
3. **Comprehensive Metabolic Panel (`LOINC 24323-8`) — ROUTINE:** Monitor K+ (previously `3.69 mmol/L`), Ca, renal, and hepatic function prior to medication changes.
4. **Lipid Panel (`LOINC 57698-3`) — ROUTINE:** Baseline metabolic screening prior to potential atypical antipsychotic augmentation.
5. **Hemoglobin A1c (`LOINC 4548-4`) — ROUTINE:** Baseline glycemic status (`E11.49`) prior to potential atypical antipsychotic or mirtazapine therapy.

### 5. Follow-Up
- **Urgent psychiatric follow-up within 1 week** (in-person or synchronous video) to complete C-SSRS, PHQ-9, GAD-7, allergy documentation, and structured weight/vitals, review ECG and lab results, finalize medication reconciliation, and initiate the cross-taper. Coordinate closely with PCP and rheumatology.