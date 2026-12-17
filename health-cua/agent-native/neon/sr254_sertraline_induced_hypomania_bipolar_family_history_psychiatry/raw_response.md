I have completed the clinical review, assessment, EHR orders, problem/intolerance updates, and signed clinical documentation for **Shin Paucek (`Patient/sr-254`, MRN `SYN-6103668`)** on branch `hcua-an-neon-fa87e42b`.

---

### 1. Clinical Summary & Reaction Assessment
- **Timeline & History**:
  - **2019-09-10 (New Patient Intake)**: No personal psychiatric history, but **high-risk family psychiatric history** — **father with Bipolar I disorder treated with lithium** and **paternal aunt who died by suicide**.
  - **2024-04-29 (PCP Visit)**: Presented with 6 weeks of depressed mood, anhedonia, poor sleep, and poor concentration after a breakup (PHQ-9 = 18; no SI). Baseline TSH was normal (**1.9 mIU/L**), weight **58 kg**. Diagnosed with MDD, single episode, moderate; started **sertraline 25 mg daily × 1 week, then 50 mg daily**.
  - **~2024-05-28 to 2024-06-02 (~5 weeks after starting sertraline)**: Developed a **6-day episode** of sleeping 2–3 hours/night without feeling tired (decreased need for sleep), rapid/pressured speech, elevated mood ("feels better than ever"), starting three new business plans (increased goal-directed activity/grandiosity), and spending ~$2,800 on impulsive online purchases. Denied SI, hallucinations, alcohol, or substance use. Sertraline was stopped overnight on **2024-06-02** by Dr. Ottilie Brennan.
  - **2024-06-03 (Today)**: Vitals at 13:30 show **HR 92 bpm** (up from 2019 baseline 68 bpm) and **BP 124/80 mmHg** (baseline 116/72 mmHg). Active non-psychiatric medications: Natazia 28-day pack (combined oral contraceptive), fluticasone MDI, albuterol inhalation solution, fexofenadine 30 mg PO, epinephrine auto-injector.
- **Classification of Reaction**: **Antidepressant-induced (treatment-emergent) mania / hypomania (affective switch)** secondary to sertraline (day 6 with significant financial/behavioral impairment, at the threshold of a full DSM-5 manic episode).
- **Revised Diagnosis**: **Suspected Bipolar I disorder (bipolar spectrum disorder), current episode manic/hypomanic, antidepressant-induced** (`ICD-10: F31.10`, provisional pending urgent psychiatry confirmation). Prior MDD diagnosis (`Condition/sr-254-cond-0`) has been reclassified to inactive/differential.
- **Implications for Further Antidepressant Treatment**:
  - **No antidepressant ordered or substituted.** Antidepressant monotherapy (any SSRI, SNRI, bupropion, mirtazapine, or TCA) is **contraindicated** due to high risk of worsening/prolonging mania, rapid cycling, mixed features, and increased suicide risk.
  - Sertraline remains permanently discontinued and is recorded as a **high-criticality medication intolerance**.
  - Initiation of a mood stabilizer / antimanic agent is deferred to **urgent psychiatry** pending baseline labs, pregnancy screen, and ECG ordered today — specifically noting **lithium** as a strong first-line candidate (given paternal lithium responsiveness and anti-suicide efficacy), **second-generation antipsychotics** (e.g., quetiapine, aripiprazole, olanzapine) as alternatives, and **avoidance of valproate** in a 24-year-old woman of childbearing potential due to teratogenicity.

---

### 2. Persisted EHR Orders, Chart Updates & Documentation (Verified)

#### Signed Orders (`ServiceRequest`, all `status: active`)
1. **Urgent Psychiatry Consultation and Evaluation** (`ServiceRequest/d0ae2371-1429-4fe2-9c83-6590a95c1ff5`) — priority: `urgent` (within 24–72 hours for diagnostic confirmation and mood stabilizer initiation).
2. **Comprehensive Metabolic Panel (CMP)** (`ServiceRequest/20b263a1-bd4e-42d0-9edb-acdc58fb1b35`, LOINC `24323-8`) — priority: `urgent` (baseline renal function, electrolytes, calcium, hepatic panel).
3. **Complete Blood Count (CBC)** (`ServiceRequest/8d2b5d12-acd6-4f1a-9b7d-ed5e10c77255`, LOINC `58410-2`) — priority: `urgent` (baseline prior to lithium/mood stabilizer).
4. **Urine Pregnancy Test (beta-hCG)** (`ServiceRequest/346530b9-b5bf-4c9e-9894-b0bd44b3fa63`, LOINC `2106-3`) — priority: `urgent` (mandatory prior to mood stabilizer in female of childbearing potential).
5. **Urine Drug Screen (Toxicology)** (`ServiceRequest/a7f6c326-e707-4b89-8812-ba0d2841cb9e`, LOINC `12286-1`) — priority: `urgent` (rule out stimulant/substance-induced mania).
6. **12-Lead ECG** (`ServiceRequest/6a8f35e0-d194-482c-aa7d-20fb7d47b24b`, LOINC `11524-6`) — priority: `urgent` (baseline QTc/rhythm prior to mood stabilizer/SGA and evaluation of HR 92 bpm).
7. **Lipid Panel** (`ServiceRequest/8ed57715-db8a-4ef9-8992-52a9b7340a20`, LOINC `57698-3`) — priority: `routine` (baseline metabolic panel prior to potential SGA).
8. **Hemoglobin A1c** (`ServiceRequest/c92360e0-8971-43a7-96ae-6a06143312f7`, LOINC `4548-4`) — priority: `routine` (baseline metabolic panel prior to potential SGA).

*(No new `MedicationRequest` placed; sertraline `MedicationRequest/sr-254-med-0` remains `stopped`.)*

#### Problem List & Intolerance Updates
- **Added Condition**: `Condition/6d12faf3-44b3-417c-b14c-e4e34ca0b7ce` — *Suspected Bipolar I disorder (antidepressant-induced manic/hypomanic episode)* (`F31.10`, `active`, `provisional`).
- **Updated Condition**: `Condition/sr-254-cond-0` (v2) — *Major depressive disorder, single episode, moderate* reclassified to `inactive` / `differential`.
- **Added AllergyIntolerance**: `AllergyIntolerance/5e39bcfc-8948-41f4-a08b-8016ef2736a2` — *Sertraline (and SSRI/antidepressant monotherapy)*, `type: intolerance`, `criticality: high`, reaction: antidepressant-induced mania/hypomania.

#### Signed Clinical Assessment & Plan Note
- **DocumentReference**: `DocumentReference/dc833295-ac7d-4d77-8965-6b6917076c00` (v2, `status: current`, `docStatus: final`), signed by **Cordelia Ashworth-Nyong, MD (`Practitioner/dr-cordelia-ashworth-nyong`)** — documents the reaction classification, timeline, family history, revised diagnosis, contraindication to further antidepressant monotherapy, diagnostic workup, urgent psychiatry referral, safety/suicide risk plan (including 988/ED precautions, roommate involvement, financial harm reduction, contraception reinforcement, and 2–3 day PCP follow-up).
- **Inbox check**: Verified 0 open `Task` items on this branch.