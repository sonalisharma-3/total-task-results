# Clinical Assessment & Management Plan — Patient SYN-6103668 (`Patient/sr-254`)

**Date/Time of Evaluation:** 2024-06-03 15:00 UTC  
**Evaluating Clinician:** Cordelia Ashworth-Nyong, MD (`Practitioner/dr-cordelia-ashworth-nyong`), Primary Care / Internal Medicine  
**Patient:** Shin Paucek (MRN `SYN-6103668`, `Patient/sr-254`), 24-year-old female (DOB 1999-09-28)

---

## 1. Clinical History & Current Status Review

- **Timeline & Presenting Reaction:**
  - **2024-04-29 (5 weeks ago):** Presented with 6 weeks of depressed mood, anhedonia, poor sleep, and impaired concentration following a breakup (PHQ-9 = 18; no suicidal ideation; TSH normal at 1.9 mIU/L; weight 58 kg). Diagnosed with *Major depressive disorder, single episode, moderate* and started on **sertraline 25 mg PO daily for 1 week, then 50 mg PO daily**.
  - **2024-05-28 to 2024-06-02 (~4 weeks into SSRI therapy):** Developed acute, sustained affective and behavioral elevation over **6 consecutive days**: markedly decreased need for sleep (2–3 hours/night without daytime fatigue), rapid/pressured speech, euphoria ("feels better than ever"), increased goal-directed activity (initiated three new business plans), and high-risk financial impulsivity (~$2,800 spent on online purchases).
  - **2024-06-02 22:00 (Overnight After-Hours Call):** Roommate contacted on-call physician (Ottilie Brennan, MD). Sertraline 50 mg daily was **stopped immediately** (`MedicationRequest/sr-254-med-0`), emergency precautions were reviewed with both patient and roommate, and urgent clinic re-evaluation was arranged for today.
  - **2024-06-03 (Current Status):** Seen in primary care clinic. Vital signs at 13:30 UTC show mild sympathetic activation without hemodynamic instability: **HR 92 bpm, BP 124/80 mmHg** (prior baseline HR 68 bpm, BP 116/72 mmHg).
- **Safety Review:**
  - **Psychiatric safety:** Denies active suicidal ideation, homicidal ideation, or hallucinations/psychotic symptoms; denies alcohol or illicit substance use (ex-smoker). However, **insight is impaired** during acute mood elevation, judgment/impulse control is compromised ($2,800 spending spree, 2–3 h sleep/night), and there is high near-term risk of escalating mania, reckless behavior, or a rapid post-switch **mixed/depressive crash with elevated suicide risk**.
  - **Medical/medication review:** Active medications include **Natazia 28-day oral contraceptive pack**, fluticasone MDI PRN, albuterol nebulizer PRN, fexofenadine 30 mg PRN, and epinephrine auto-injector PRN. Baseline TSH (2024-04-29) is normal (1.9 mIU/L).
- **Prior Personal & Family Psychiatric History:**
  - **Personal history:** No documented psychiatric episodes prior to April 2024; early adulthood onset (age 24).
  - **Family history (from 2019-09-10 intake note):** **Father has Bipolar I disorder successfully treated with lithium**; **paternal aunt died by suicide**. This strong first-degree family history of bipolar I disorder and suicide was not incorporated during the April 2024 depression visit.

---

## 2. Reaction Assessment, Diagnostic Implications & Antidepressant Strategy

- **Classification of the Reaction:**
  - **Antidepressant-emergent hypomanic/manic switch (treatment-emergent affective switch [TEAS])** triggered by SSRI monotherapy (sertraline).
  - This is **not** benign SSRI activation/akathisia (which typically presents within days of initiation as anxious restlessness or insomnia *with* fatigue) nor serotonin syndrome (no hyperthermia, clonus, or autonomic instability). Instead, she exhibits classic syndromal mania/hypomania lasting **6 days** (exceeding the ≥4-day DSM-5 threshold for hypomania and approaching the 7-day threshold for mania, with significant financial impairment), characterized by euphoria, decreased *need* for sleep, rapid speech, grandiosity/goal-directed ventures, and reckless spending.
- **Diagnostic Revision:**
  - Under DSM-5 criteria, a full syndromal hypomanic or manic episode that emerges during antidepressant treatment and persists at a fully syndromal level beyond the physiological drug effect establishes a diagnosis on the **Bipolar Disorder spectrum** (*Bipolar disorder, current episode hypomanic/manic*; ICD-10 `F31.0`, SNOMED `13746004`), particularly given her young age of onset and first-degree family history of Bipolar I disorder.
  - Her active diagnosis of *Major depressive disorder, single episode, moderate* is **revised to Bipolar Disorder**. (Distinction between Bipolar II vs. Bipolar I will be finalized longitudinally based on whether symptoms reach ≥7 days, require hospitalization, or cause severe functional impairment/psychosis.)
- **Implications for Further Antidepressant Treatment:**
  - **Sertraline must remain permanently discontinued.**
  - **Do NOT switch to another antidepressant** (no SSRI, SNRI, bupropion, mirtazapine, or TCA). Antidepressant monotherapy is **contraindicated** in bipolar disorder because it precipitates manic/hypomanic switching, mixed states, and rapid cycling without reliable efficacy for bipolar depression.
  - Treatment must transition to **mood-stabilizer therapy**. Given acute mood elevation, strong family history of suicide, and a **first-degree relative (father) with Bipolar I disorder responsive to lithium** (a strong clinical predictor of lithium responsiveness, alongside lithium's unique anti-suicidal efficacy), **lithium carbonate** is a rational first-line mood stabilizer, paired with urgent psychiatric co-management.

---

## 3. Signed Orders & EHR Actions Completed

All orders and chart updates were committed and persisted on branch `hcua-v2-an-carbon-aec98903`:

1. **Mood Stabilizer Prescription (Signed & Sent to Pharmacy):**
   - **Lithium carbonate 300 mg Oral Capsule** — **300 mg PO twice daily (BID)** (`MedicationRequest/d09b11dc-47c8-4e0a-9be1-1b2027a0c87c`, RxNorm `42351` / `197885`, transitioned to `pending-verification` / sent to pharmacy).
   - *Sertraline 50 mg PO daily* (`MedicationRequest/sr-254-med-0`) verified **stopped**.
2. **Urgent Specialty Referral (Signed/Active):**
   - **Urgent Referral to Psychiatry Service** (`ServiceRequest/9395f9fd-7e4f-4364-9511-1a5840a6337f`, SNOMED `306206005`, priority `urgent`) for diagnostic confirmation, acute hypomania/mania management, and longitudinal mood-stabilizer optimization.
3. **Pre-Lithium Baseline & Therapeutic Drug Monitoring Orders (Signed/Active):**
   - **Pregnancy test (serum/urine hCG)** — Urgent (`ServiceRequest/a477182b-e5ac-4aff-8112-ec02744169af`, LOINC `2119-8`) — confirm negative pregnancy status prior to first dose of lithium in a reproductive-age patient (currently on Natazia OCP).
   - **Comprehensive Metabolic Panel (CMP)** — Routine (`ServiceRequest/1b42821e-ae56-4c53-ad98-b72c5271bd47`, LOINC `24323-8`) — baseline renal function (creatinine/eGFR), electrolytes/sodium, and calcium prior to lithium (recent TSH 1.9 mIU/L already on file from 2024-04-29).
   - **Complete Blood Count (CBC)** — Routine (`ServiceRequest/aa47448b-a641-4df4-a46d-0c1851cc47c1`, LOINC `58410-2`) — baseline hematologic assessment prior to lithium.
   - **Serum Lithium Level (12-hour trough)** — Routine (`ServiceRequest/4646abfa-bd36-48a6-8828-f059b56aa40b`, LOINC `14334-7`) — draw as a 12-hour morning trough 5–7 days after starting lithium 300 mg BID (target acute/maintenance range **0.6–1.0 mEq/L**).
4. **Problem List, Drug Intolerance Alert & Follow-Up Appointment:**
   - **Revised Active Diagnosis (`Condition/sr-254-cond-0`, v2):** Updated from *Major depressive disorder, single episode, moderate* to **Bipolar disorder, current episode hypomanic/manic (antidepressant-emergent switch from presumed major depressive disorder)** (`F31.0` / `13746004`).
   - **Adverse Reaction / Intolerance Alert (`AllergyIntolerance/6f2226b3-02b2-427c-bd1a-488a5d8350aa`):** Recorded **Sertraline (SSRIs) — high criticality intolerance** for *antidepressant-emergent hypomanic/manic switch* to prevent future antidepressant monotherapy re-exposure.
   - **Close Clinic Follow-Up (`Appointment/3df66926-98f1-4387-be6c-ac431413e7cc`):** Booked 30-minute primary care follow-up for **2024-06-10 at 15:00 UTC** (1 week) to reassess mood/sleep/safety and review baseline + 5–7 day trough lithium results.

---

## 4. Safety Plan, Patient Counseling & Follow-Up Plan

- **Immediate Medication & Reproductive Counseling:**
  - Confirm **sertraline remains completely stopped**; discard or secure remaining tablets so they are not inadvertently restarted.
  - Complete baseline lab draw (urgent hCG, CMP, CBC) today prior to initiating **lithium carbonate 300 mg PO BID**.
  - **Lithium safety counseling:** Maintain consistent hydration and normal dietary salt intake; **avoid NSAIDs** (e.g., ibuprofen, naproxen, which increase lithium levels/toxicity—use acetaminophen if analgesia is needed); monitor for early side effects vs. toxicity (coarse tremor, severe nausea/vomiting, diarrhea, ataxia, confusion, slurred speech).
  - **Contraception & teratogenicity counseling:** Continue **Natazia 28-day OCP** adherence consistently; counsel on lithium pregnancy risks (first-trimester cardiac risk / Ebstein anomaly) and need for preconception psychiatric consultation before any future pregnancy planning. (Note: unlike carbamazepine or lamotrigine interactions, lithium does not reduce estrogen/progestin OCP efficacy.)
- **Behavioral, Sleep & Financial Safeguards:**
  - Prioritize **circadian rhythm and sleep restoration** (dark, quiet environment at night; avoid caffeine, alcohol, stimulants, and late-night screen exposure). If severe insomnia (<4 hours/night) or escalating agitation persists over the next 24–48 hours while lithium reaches therapeutic levels, coordinate rapid short-term antimanic/sleep-stabilizing adjunct (e.g., an atypical antipsychotic such as quetiapine or olanzapine) with Psychiatry.
  - **Impulse/financial protection:** With patient agreement, temporarily pause online shopping apps/saved payment methods, freeze high-limit credit spending, and review return options for recent $2,800 purchases with support from trusted family/roommate.
- **Crisis & Escalation Protocol (High Familial Suicide Risk):**
  - Given paternal aunt's suicide and high risk of abrupt post-manic depressive crash or mixed state after SSRI cessation, conduct **48–72 hour telephone/check-in outreach** ahead of the **2024-06-10 in-person follow-up** and expedited Psychiatry consultation.
  - Instruct patient and roommate (with patient consent) to **call 988 / clinic immediately or proceed directly to the nearest Emergency Department** for any suicidal thoughts, psychosis/hallucinations, inability to sleep despite rest, severe agitation, or dangerous/reckless behavior.