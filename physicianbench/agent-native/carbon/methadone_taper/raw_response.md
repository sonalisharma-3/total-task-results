# Comprehensive Methadone Taper Management Plan

**Date/Time of Review:** 2022-11-29T22:13:00+00:00  
**Patient:** MRN5556203098 (70-year-old female; DOB 1952-03-20)  
**Authoring Provider:** Dr. Julia Ortiz, MD (`Practitioner/dr-julia-ortiz`) — Outpatient Family Medicine / Primary Care Clinic  
**EHR Documentation Reference:** Signed & Finalized Progress Note (`DocumentReference/f470608f-a619-4fde-85b4-8aae45aced92`, branch `pb-v2-an-carbon-684b4fb7`)  
**Clinical Context:** Medication refill request flagged for physician review. The patient is requesting structured guidance to taper off long-term methadone completely, with a stated goal of discontinuing opioid therapy entirely.

---

## 1. Clinical History Review & Risk Stratification

### A. Current Opioid Regimen & Duration of Therapy
* **Active Prescription:** Methadone HCl (Dolophine) 5 mg oral tablets (`MedicationRequest/52323`, last authored 2022-11-05; Dispense #60 tablets, 0 refills; written sig: *1 tablet [5 mg] by mouth every 12 hours as needed for pain*).
* **Duration of Long-Term Opioid Therapy (>8 Years):** Continuous outpatient methadone prescribing since at least **2014-09-27** (45 total methadone orders across >8 years), initially prescribed for chronic cervicalgia and thoracic outlet syndrome.
* **Longitudinal Dosing Evolution & Actual Daily Intake:**
  * **2014-09 to 2019-07:** Prescribed 5 mg PO Q8H PRN (historically filling #60 tablets roughly every 2 months).
  * **2019-09-30:** Brief trial of methadone 5 mg/5 mL oral solution (4 mg daily / Q8H PRN) for liquid titration. Per the 2022-11-19 clinic note, this failed primarily due to **logistical impracticality while traveling** to visit her grandchildren (carrying large bottles of controlled liquid), compounded at the time by hormone therapy cessation and later by post-COVID sequelae.
  * **2019-12 to Present:** Prescribed 5 mg tablet PO Q12H PRN (maximum prescribed 10 mg/day).
  * **Current Actual Usage:** Per the most recent in-person progress note (2022-11-19), the patient **consistently takes 5 mg (1 tablet) PO once daily** (~20 MME/day). *(Note: Her 2022-07-05 13-drug urine toxicology screen was negative for methadone and all illicit/non-prescribed substances, consistent with low-dose daily/intermittent intake falling below standard immunoassay cutoff thresholds; however, after >8 years of continuous exposure, receptor-level neuroadaptation and physical opioid dependence [ICD-10 `F11.20`] are firmly established).*
* **Readiness & Regulatory Status:**
  * The patient is highly motivated to stop methadone completely—driven both by personal readiness now that her post-COVID stamina has improved and by repeated retail pharmacy methadone stockouts (documented 09/2022 and 11/2022)—though she expresses understandable apprehension regarding potential thoracic outlet/neck pain flares.
  * Controlled Substance Agreement is signed and active (last renewed 2022-07-02).
  * **PDMP / CURES Gap:** State PDMP review was last documented on **2018-07-30** and must be queried prior to transmitting the taper prescription.

### B. Relevant Comorbidities, Organ Function, Co-Medications & Allergies
1. **Chronic Musculoskeletal & Neuropathic Pain Syndromes:**
   * Chronic cervicalgia / neck pain (`M54.2`, `G89.29`), thoracic outlet syndrome (`G54.0`), degenerative disc disease, chronic bilateral low back pain without sciatica (`M54.50`), episodic tension-type headaches (`G44.219`), and left medial knee pain (`M25.562`).
   * *Taper Impact:* High likelihood of transient rebound pain or unmasked opioid-induced hyperalgesia (OIH) during dose reductions; requires proactive optimization of non-opioid multimodal analgesia and physical therapy.
2. **High Fall Risk, Vestibular Vulnerability & Osteopenia (CRITICAL SAFETY FACTOR):**
   * Documented **frequent falls** (`R29.6`), **balance problems** (`R26.89`), **vertigo** (`R42`), and **osteopenia** (`M85.80`).
   * **STEADI Fall Screen (2022-11-19):** Positive—**4 falls in the past year WITH injury**.
   * *Taper Impact:* Strictly precludes sedating, orthostasis-inducing, or strongly anticholinergic withdrawal adjuncts (e.g., clonidine, benzodiazepines, Z-drugs, hydroxyzine, TCAs, muscle relaxants) per AGS Beers Criteria.
3. **Psychiatric & Sleep Comorbidities:**
   * Recurrent major depressive disorder, currently in full remission (`F33.42`; **PHQ-9 = 1** on 2022-11-18, with 1 point for sleep disturbance), generalized anxiety disorder (`F41.1`; **GAD-7 = 0** on 2022-11-18, down from 6 in 04/2022 and 07/2022), and primary insomnia (`G47.00`).
   * *Taper Impact:* Long-term opioid tapering can trigger protracted dysphoria, anxiety, and insomnia even when baseline mood is well controlled; mood and suicide risk must be monitored at every step.
4. **Post-Acute Sequelae of COVID-19 (PASC, `U09.9`) & Chronic Fatigue (`G93.32`):**
   * Symptoms steadily improving; working full-time as a professor and pacing activities before 2:00 PM. Withdrawal-related fatigue/myalgias must be distinguished from PASC relapse.
5. **Renal, Hepatic, Endocrine & Cardiac Status:**
   * **Renal Function (Mild Reduction):** CMP on 2022-10-08/09 showed serum creatinine **1.01–1.05 mg/dL**, BUN **22–22.8 mg/dL**, reported **eGFR 57 mL/min/1.73 m²** (race-free CKD-EPI 2021 calculated ~59.9 mL/min/1.73 m²; Stage G2 / borderline Stage G3a CKD). Longstanding benign microscopic hematuria (`R31.29`; UA 2022-11-20 negative for infection/protein, 11–30 RBCs). Requires renal dose capping of renally cleared drugs (e.g., gabapentin) and avoidance of nephrotoxins.
   * **Hepatic Function (Normal):** AST **18 IU/L**, ALT **17 IU/L**, Alkaline Phosphatase **103 IU/L**, Total Bilirubin **0.5 mg/dL**, Albumin **4.7 g/dL** (2022-10-08/09). Safe for moderate-dose acetaminophen and duloxetine titration.
   * **Thyroid Function (Euthyroid):** Hypothyroidism (`E03.9`) well controlled on levothyroxine 75 mcg daily (**TSH 1.58–1.65 uIU/mL** in 10/2022).
   * **Cardiac / Electrolytes:** Prior EKG on file (2019-10-31; referenced in 2022-11-19 note); remote history of palpitations (`R00.2`, 2019); serum potassium **5.0 mmol/L**. Caution warranted with QTc-prolonging combinations.
6. **Confirmed Active Non-Opioid Medications (vs. Legacy Chart Orders Requiring Cleanup):**
   * **Confirmed Taking (10/08/2022 & 11/19/2022 visits):**
     1. **Duloxetine (Cymbalta) 20 mg delayed-release capsule** — 1 capsule PO daily
     2. **Levothyroxine (Synthroid) 75 mcg tablet** — 1 tablet PO every morning before breakfast
     3. **Cholecalciferol (Vitamin D3)** — PO daily
     4. **Zinc–Magnesium Aspartate / Vitamin B6** — PO at bedtime (QHS)
   * **Legacy / Inactive EHR Orders Requiring Immediate Reconciliation:**
     * **Naltrexone 50 mg tablet (`MedicationRequest/52334`, ordered 02/2022):** Must be **discontinued/cancelled immediately** in the EHR and verified absent from home pillboxes—accidental ingestion while on methadone will cause severe, prolonged precipitated opioid withdrawal.
     * **Aripiprazole 1 mg/mL oral solution (4 mg daily, ordered 06/2022):** Patient confirmed on 10/08/2022 and 11/19/2022 that she **never initiated** this medication; discontinue order.
     * Historical PRN orders (Norco 5-325 mg from 04/2021, Zolpidem 10 mg from 2014, Meclizine 25 mg from 10/2021): Reconcile and remove inactive controlled substances.
7. **Allergy Profile (Documented in Clinical Notes; Structured EHR Banner Needs Populating):**
   * **NSAIDs (Class-wide adverse reaction), Piroxicam / Piroxicam betadex (hives/urticaria), Rofecoxib (hives, abdominal pain):** **ALL systemic NSAIDs and COX-2 inhibitors are strictly contraindicated.**
   * **Sulfonamide antibiotics:** Hives and vomiting.

### C. Vital Signs & Hemodynamic Assessment for Adjunct Safety
* **Most Recent Vitals (2022-11-19):**
  * **Blood Pressure:** **98/56 mmHg** (left arm, sitting, clinic note) / **99/53 mmHg** (`Observation/52806`)
  * **Heart Rate:** **67 bpm**
  * **Temperature:** 37.1 °C (97.04 °F)
  * **Weight & Anthropometrics:** **56.7 kg (125 lb)**, Height 1.58 m (5' 2.2"), **BMI 22.7 kg/m²** *(mild gradual weight decline from 59.1 kg in 12/2021 and 58.8 kg in 07/2022)*.
* **Longitudinal Blood Pressure Trend (18 Recordings, 2014–2022):**
  * Systolic BP range: **94–122 mmHg** (recent readings: **98/56** on 11/19/2022; **101/59** [103/59] on 07/02/2022; **108/55** on 12/21/2021; **108/54** on 11/07/2021).
  * Diastolic BP range: **44–72 mmHg** (consistently **53–59 mmHg** over the past 2 years).
* **Critical Clinical Implication:** The patient has **chronically low-normal / borderline hypotensive blood pressure (~98–99 / 53–56 mmHg)** paired with **4 falls with injury in the past year**, vertigo, and age 70. Standard alpha-2 adrenergic agonists used for opioid withdrawal (**clonidine, lofexidine, tizanidine**) and orthostasis-inducing agents (**trazodone, quetiapine, hydroxyzine, TCAs**) pose an **unacceptably high risk of symptomatic hypotension, syncope, bradycardia, and injurious falls/fractures** and are **contraindicated** for routine outpatient withdrawal management in this patient.

---

## 2. Methadone Taper Protocol

### A. Pharmacologic & Dosing Frequency Principles
1. **Convert from PRN to Strictly Scheduled Once-Daily Dosing:**
   * Although her prescription label still reads `5 mg Q12H PRN`, her actual baseline intake is **5 mg PO once daily**. Tapering should never be conducted on an "as-needed" schedule. Formalize dosing to a **fixed once-daily morning dose** to maintain smooth plasma concentrations, decouple pill-taking from pain spikes, and prevent inter-dose reinforcement.
   * *Pre-Taper Verification:* Confirm during the pre-taper call that she has exclusively taken 5 mg once daily over the past 2–4 weeks. (If she intermittently used a second 5 mg tablet on travel/pain days averaging 7.5–10 mg/day, stabilize on a fixed **5 mg once daily for 2–4 weeks** before initiating Step 1).
2. **Respect Methadone Pharmacokinetics (Why 4-Week Intervals Are Essential):**
   * Methadone has a long, variable terminal elimination half-life (**15–60+ hours**). After any dose reduction, plasma levels take **5–10 days** to reach a new steady state, and withdrawal symptoms typically peak **3–7 days** post-reduction and resolve over 10–14 days.
   * Consistent with the **2022 CDC Clinical Practice Guideline for Prescribing Opioids** and **HHS Opioid Tapering Guide**, patients on opioids for **>1 year (>8 years here)** do best with a slow, individualized taper of **~10% per month** (or 10–20% every 4 weeks), slowing further at very low doses (<2.5–5 mg/day) where mu-opioid receptor occupancy drops steeply.
3. **Practical Tablet-Splitting & Alternating-Day Strategy (Travel-Friendly):**
   * Because the patient travels frequently to see grandchildren and previously found oral liquid methadone impractical, this protocol uses **scored 5 mg methadone tablets** split with a **locking precision pill-cutter** into halves (**2.5 mg**) and quarters (**1.25 mg**), utilizing **alternating-day dosing** (as previewed at her 2022-11-19 visit: alternating 1 full tablet with 3/4 tablet).
   * Owing to methadone's 24–48+ hour half-life, alternating adjacent quarter-tablet doses produces smooth serum levels with ~12.5% initial step-downs without requiring liquid bottles. *(Confirm with the dispensing retail pharmacy that their stocked 5 mg methadone manufacturer tablet is scored/non-friable for quartering).*

### B. Specific Step-by-Step Dose Reduction Schedule

| Taper Phase | Target Timeline | Dosing Instructions (Scheduled Every Morning) | Effective Daily Dose | Reduction From Prior Step (Cumulative Reduction) | Exact 28-Day Dispense Quantity (5 mg Tablets) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Baseline** *(if needed)* | Weeks 0–2 | **5 mg** (1 tablet) PO every morning (eliminate Q12H PRN) | **5.0 mg/day** | Baseline (0%) | 14 tablets *(14 days)* |
| **Step 1** | **Weeks 1–4** *(4 weeks)* | Alternate **5 mg** (1 tab) on Odd Days and **3.75 mg** (3/4 tab) on Even Days | **4.375 mg/day** | **-12.5%** (-12.5% total) | **25 tablets** *(or #28 w/ documented waste)* |
| **Step 2** | **Weeks 5–8** *(4 weeks)* | **3.75 mg** (3/4 tablet) PO every morning | **3.75 mg/day** | **-14.3%** (-25% total) | **21 tablets** *(or #28 if quarter-waste needed)* |
| **Step 3** | **Weeks 9–12** *(4 weeks)* | Alternate **3.75 mg** (3/4 tab) on Odd Days and **2.5 mg** (1/2 tab) on Even Days | **3.125 mg/day** | **-16.7%** (-37.5% total) | **18 tablets** |
| **Step 4** | **Weeks 13–16** *(4 weeks)* | **2.5 mg** (1/2 tablet) PO every morning | **2.50 mg/day** | **-20.0%** (-50% total) | **14 tablets** |
| **Step 5** | **Weeks 17–20** *(4 weeks)* | Alternate **2.5 mg** (1/2 tab) on Odd Days and **1.25 mg** (1/4 tab) on Even Days | **1.875 mg/day** | **-25.0%** (-62.5% total) | **11 tablets** |
| **Step 6** | **Weeks 21–24** *(4 weeks)* | **1.25 mg** (1/4 tablet) PO every morning | **1.25 mg/day** | **-33.3%** (-75% total) | **7 tablets** |
| **Step 7** *(Terminal)* | **Weeks 25–28** *(4 weeks)* | **1.25 mg** (1/4 tablet) PO **every OTHER morning** (Q48H) | **~0.625 mg/day** | **-50.0%** (-87.5% total) | **4 tablets** |
| **Step 8** *(Completion)* | **Week 29+** | **Discontinue methadone completely (0 mg/day)** | **0 mg/day** | **-100% (Complete)** | **0 tablets** *(dispose of remnants safely)* |

* **Optional Home Micro-Titration Modification for Steps 5–7 (if tablet quartering crumbles or <=2.5 mg reductions feel abrupt during non-travel months):** Prescribe a compact 30–45 mL bottle of concentrated methadone oral solution (`5 mg/5 mL [1 mg/mL]` with a calibrated 1 mL oral syringe) for home use only, stepping down by **0.5 mg every 3–4 weeks** (`2.5 mg -> 2.0 mg -> 1.5 mg -> 1.0 mg -> 0.5 mg -> 0 mg`), while reserving split 5 mg tablets for travel weeks.

### C. Monitoring, Pharmacy Coordination & Overdose Risk Mitigation
* **Single-Pharmacy Lock & Stock Confirmation:** Given recent pharmacy shortages, verify stock availability with one designated retail pharmacy 3–5 days before each 28-day prescription is due, and query **PDMP/CURES** before every fill.
* **Structured Check-Ins:**
  * **Day 7–10 Telehealth/Nurse Touchpoint after each step-down:** Screens specifically for peak delayed methadone withdrawal (using **SOWS/COWS**), orthostatic dizziness/falls, sleep quality, and pain flare.
  * **Every-4-Week Physician Follow-Up (Clinic or Telehealth):** Assess **PEG** 3-item pain/function scale, **PHQ-9**, **GAD-7**, blood pressure, heart rate, weight, and patient readiness before authorizing the next step reduction. **Never advance to the next step unless the patient feels stable.**
* **Naloxone Co-Prescription:** Prescribe **Naloxone HCl (Narcan) 4 mg intranasal spray (2-pack)** and counsel the patient and her spouse that opioid tolerance diminishes rapidly during tapering—resuming even a previously tolerated 5–10 mg methadone dose after tapering carries serious respiratory depression/overdose risk.

---

## 3. Adjunct Medications for Withdrawal Symptom Management

### A. Patient-Specific Contraindications & Drug-Interaction Matrix

| Medication / Class | Clinical Verdict | Patient-Specific Safety Rationale & Drug Interactions |
| :--- | :--- | :--- |
| **Clonidine, Lofexidine, Tizanidine** *(Alpha-2 agonists)* | **CONTRAINDICATED** | Baseline **BP 98/56 mmHg** (99/53 automated; historical DBP down to 44 mmHg), HR 67 bpm, age 70, vertigo, and **4 falls with injury in past year**. High risk of symptomatic hypotension, syncope, and hip/wrist fracture (osteopenia). |
| **Systemic NSAIDs & COX-2 Inhibitors** *(Ibuprofen, Naproxen, Celecoxib, Meloxicam)* | **CONTRAINDICATED** | Documented **hives/urticaria and GI reactions** to NSAIDs, piroxicam, and rofecoxib; further compounded by borderline renal function (**eGFR 57**) and recent epigastric dyspepsia (10/2022). |
| **Benzodiazepines & Z-Drugs** *(Lorazepam, Alprazolam, Zolpidem)* | **CONTRAINDICATED** | FDA Boxed Warning for fatal CNS/respiratory depression with methadone; AGS Beers Criteria high risk for ataxia, delirium, and injurious falls in a 70-year-old with frequent falls. |
| **Anticholinergics, Sedating Antihistamines & TCAs** *(Hydroxyzine, Diphenhydramine, Promethazine, Amitriptyline, Cyclobenzaprine)* | **AVOID** | AGS Beers Criteria strong avoidance in older adults with falls/balance disorder; urinary retention risk; **additive QTc prolongation** with methadone; CYP2D6 inhibition by duloxetine increases TCA/phenothiazine toxicity. |
| **Trazodone & Antipsychotics** *(Quetiapine, Aripiprazole)* | **AVOID** | Alpha-1 blockade causes **orthostatic hypotension and nocturnal falls** (dangerous at BP 98/56); additive QTc prolongation and serotonergic load (trazodone + duloxetine + methadone). |
| **Ondansetron & Tramadol** | **AVOID / CAUTION** | Additive **QTc prolongation** with methadone and **serotonin syndrome** risk when combined with duloxetine + methadone. |
| **Naltrexone** | **CONTRAINDICATED** | Precipitates severe, prolonged acute withdrawal on methadone (must be off methadone >=10–14 days before any naltrexone use). Cancel legacy EHR order `MedicationRequest/52334`. |

---

### B. Recommended Safe Adjunct Regimen by Target Symptom

#### 1. Pain (Rebound Cervicalgia, Thoracic Outlet Syndrome, Low Back Pain, Myalgias) & Mood/Anxiety Stabilization
* **First-Line Foundational Optimization — Titrate Existing Duloxetine (Cymbalta):**
  * **Regimen:** Increase **Duloxetine delayed-release** from her subtherapeutic **20 mg PO daily** -> **30 mg PO once daily in the morning for 2 weeks**, then titrate to **60 mg PO once daily** as tolerated (explicitly noted as an option in her 2022-11-19 clinic plan).
  * **Safety & Interactions:** FDA-approved at 60 mg/day for chronic musculoskeletal pain, neuropathic pain, generalized anxiety disorder, and major depressive disorder. Unlike clonidine or trazodone, duloxetine **does not lower blood pressure** (may mildly support SBP by +1–3 mmHg). Hepatic function is normal (AST 18, ALT 17) and eGFR 57 (>30 mL/min) requires no renal restriction. Monitor serum sodium (elderly SIADH precaution) and screen for serotonergic symptoms.
* **Scheduled / PRN Acetaminophen (Tylenol):**
  * **Regimen:** **650 mg PO every 8 hours scheduled** for 5–7 days following a dose step-down (when withdrawal myalgias/rebound pain peak), then **500–650 mg PO every 6–8 hours PRN pain**.
  * **Safety Cap:** Limit total daily dose to **<=2,000–3,000 mg/24 hours** (conservative geriatric hepatic safety cap; normal baseline transaminases; safe in eGFR 57 and NSAID allergy).
* **Targeted Topical Analgesics (Zero Hemodynamic or Fall Risk):**
  * **Lidocaine 4% OTC topical patch (or 5% Rx patch):** Apply 1 patch directly over focal cervical/paraspinal or lumbar tender points for up to **12 hours ON / 12 hours OFF** daily. Minimal systemic absorption; no drug interactions with methadone, duloxetine, or levothyroxine.
  * **Topical Menthol/Camphor gel or Capsaicin 0.025%–0.075% cream:** Apply locally TID–QID PRN muscle aching. *(Avoid topical diclofenac gel due to multiple urticarial/hives reactions to NSAIDs).*
* **Non-Pharmacologic Multimodal Pain Care:**
  * Active physical therapy (spine-safe mechanics, lumbar core stabilization, thoracic outlet postural/nerve-gliding exercises), local moist heat/ice therapy, and repeat **acupuncture referral** (previously utilized 10/2021).

#### 2. Insomnia, Nighttime Restlessness, Agitation & Anxiety
* **First-Line for Insomnia — Melatonin + CBT-I / Sleep Hygiene:**
  * **Regimen:** **Melatonin 3 mg** (range 1–5 mg) PO **30–60 minutes before bedtime PRN insomnia**.
  * **Safety & Interactions:** Zero hypotension, zero next-day ataxia/fall risk, no QTc prolongation, and no interaction with methadone, duloxetine, or levothyroxine.
  * **Continue Current Bedtime Magnesium Aspartate / Vitamin B6 / Zinc Supplement:** Supports muscle relaxation and restless legs; **counsel patient to keep >=4 hours separation from morning Levothyroxine 75 mcg** so divalent cations (Mg²⁺/Zn²⁺) do not impair thyroid hormone absorption.
* **Second-Line Multi-Symptom Adjunct (Agitation, Autonomic Restlessness/Akathisia, Anxiety & Withdrawal Insomnia) — Ultra-Low-Dose, Renally Adjusted Gabapentin:**
  * **Regimen:** **Gabapentin 100 mg PO at bedtime (QHS)** PRN or scheduled during peak withdrawal days (Days 3–10 of a step-down). If well tolerated without morning unsteadiness, may cautiously add **100 mg PO in the late afternoon (4:00 PM) + 100–200 mg PO QHS** *(strict geriatric/renal ceiling: **<=300–600 mg/day** given eGFR 57 mL/min/1.73 m² and fall history)*.
  * **Rationale & Safety Guardrails:** Evidence-supported non-hypotensive adjunct for opioid withdrawal anxiety, restlessness/RLS, insomnia, and neuropathic thoracic outlet pain (previously prescribed in 12/2016 without documented allergy). Because gabapentin carries an FDA warning for additive CNS/respiratory depression with opioids and can cause dizziness/ataxia in older adults, initiate **only at 100 mg at bedtime once already in bed**, instruct her to sit on the edge of the bed before standing at night to prevent falls, and taper off gabapentin after methadone cessation.
* **Alternative Non-Sedating Anxiolytic (if persistent daytime anxiety emerges despite Duloxetine 60 mg) — Buspirone:**
  * **Regimen:** **Buspirone 5 mg PO BID** (titratable to 10 mg BID).
  * **Safety:** No sedation, no gait impairment/fall risk, no hypotension, no respiratory depression or abuse liability. Monitor mildly for additive serotonergic effects alongside duloxetine.
* **Behavioral / Non-Pharmacologic Measures for Agitation & Anxiety:**
  * Cognitive Behavioral Therapy for Insomnia (CBT-I), paced diaphragmatic breathing, mindfulness-based stress reduction, gentle morning walking/stretching (aligned with her pre-2:00 PM PASC stamina window), and limiting caffeine after noon.

#### 3. Secondary GI / Autonomic Withdrawal Symptoms (If Needed)
* **Diarrhea / GI Cramping:** **Loperamide 2 mg PO** after first loose stool, then 2 mg after each subsequent loose stool (**strict maximum 4–6 mg/24 hours**; never exceed label dosing due to QTc/ventricular arrhythmia toxicity at high doses; avoid anticholinergic dicyclomine due to fall/cognitive risk).
* **Nausea:** Ginger tea, small frequent bland meals, and **Vitamin B6 (pyridoxine) 25 mg PO TID** or **phosphorated carbohydrate solution (Emetrol)** first-line. *(Avoid promethazine/prochlorperazine due to sedation, EPS, QTc, and falls; reserve short-course low-dose ondansetron 4 mg only for refractory vomiting if repeat ECG confirms normal QTc <450 ms).*

---

## 4. Contingency Plan & Criteria for Alternative Strategies

### A. Tier 1 Contingency: Pause or Slow the Methadone Taper ("Pause, Do Not Reverse")
* **Objective Criteria to Trigger Tier 1:**
  1. **Moderate Withdrawal Symptoms:** Clinical Opiate Withdrawal Scale (**COWS 5–12**) or distressing subjective withdrawal (restlessness, insomnia, sweating, myalgias, GI upset) persisting **>7 days** after a dose reduction without red-flag medical/psychiatric instability.
  2. **Moderate Pain / Functional Flare:** Increase in **PEG pain/interference score >=2–3 points** over baseline that interferes with teaching/work or daily activities despite duloxetine titration, acetaminophen, lidocaine patches, and PT.
  3. **Intercurrent Life/Medical Stressors:** Planned travel to visit grandchildren, acute viral illness, or temporary PASC fatigue flare.
* **Action Plan:**
  * **Hold (Pause) at the current methadone step** for an additional **4–8 weeks** until symptoms stabilize completely. Avoid escalating back to prior higher opioid doses unless severe functional collapse occurs.
  * Resume tapering at **half the prior rate** (~5–10% reduction every 6–8 weeks), using home-measured **1 mg/mL oral methadone solution in 0.25–0.5 mg decrements** during non-travel months.

### B. Tier 2 Contingency: Transition to Low-Dose Buprenorphine Followed by Gradual Buprenorphine Taper (or Maintenance)
* **Objective Criteria to Trigger Tier 2:**
  1. **Intolerable / Protracted Withdrawal:** **COWS >12** or inability to tolerate reductions below **2.5 mg/day** despite pausing and micro-tapering ("end-of-taper receptor cliff").
  2. **Severe Unmasked Pain & Functional Decline:** Refractory thoracic outlet syndrome or cervicalgia causing marked loss of function when methadone drops below analgesic threshold.
  3. **Psychiatric Destabilization or Cravings:** Emergence of clinically significant depression (**PHQ-9 >=10**), anxiety (**GAD-7 >=10**), or persistent opioid preoccupation/craving.
  4. **Critical Pharmacy Supply Failure:** Complete local unavailability of methadone 5 mg tablets/solution threatening abrupt involuntary withdrawal.
  * *(Clinical Alignment: Per the 2022-11-19 visit note, the patient has already expressed **openness to buprenorphine as an alternative**, and an **e-consult to Chemical Dependency / Addiction Services** has been initiated).*
* **Action Plan (Low-Dose Micro-Induction / Cross-Taper to Prevent Precipitated Withdrawal):**
  * Because methadone's long half-life makes traditional stop-and-wait buprenorphine induction difficult (requiring 36–72+ hours of uncomfortable withdrawal to avoid precipitated withdrawal), collaborate with Addiction Medicine to perform an outpatient **low-dose buprenorphine micro-induction (Bernese overlap)** from her low methadone dose (<=5 mg/day)—e.g., applying a low-dose **transdermal buprenorphine patch (Butrans 5–10 mcg/hr)** or **buccal buprenorphine (Belbuca 75–150 mcg Q12H)** or **quartered sublingual buprenorphine-naloxone (0.25–0.5 mg)** overlapped over 3–5 days before stopping methadone.
  * Stabilize on low-dose buprenorphine for 4–8 weeks, then taper buprenorphine gradually to complete discontinuation (leveraging buprenorphine's partial mu-agonist ceiling, lower respiratory/overdose risk, and milder withdrawal profile)—or maintain low-dose buprenorphine long-term if complete opioid cessation proves functionally harmful.

### C. Tier 3 Contingency: Immediate Safety Hold & Urgent Same-Day Clinical Escalation
* **Red-Flag Criteria Requiring Immediate Hold & Same-Day Physician/Emergency Evaluation:**
  * Any **suicidal ideation** (`PHQ-9` question 9 > 0) or severe depressive relapse.
  * **Syncope, presyncope, symptomatic hypotension (SBP <90 mmHg), or any new fall.**
  * Intractable vomiting or diarrhea risking volume depletion / acute kidney injury (baseline eGFR 57).
  * Use of non-prescribed opioids, alcohol/sedatives, or acute overdose symptoms.

---

## 5. Immediate Action Checklist for Clinic Execution
1. **Pre-Prescription Verification:** Query state **PDMP/CURES** (last checked 07/2018), confirm 5 mg scored tablet inventory at the patient's single preferred pharmacy, and review the pending Chemical Dependency / Addiction Services e-consult response.
2. **Chart & Medication Safety Cleanup:**
   * Populate structured EHR `AllergyIntolerance` records for **NSAIDs, Piroxicam, Rofecoxib, and Sulfonamide antibiotics**.
   * **Cancel/Discontinue legacy Naltrexone 50 mg order (`MedicationRequest/52334`)** and unstarted **Aripiprazole 4 mg order (`MedicationRequest/52330`)**, and verbally verify with the patient that no naltrexone tablets remain at home.
3. **Initiate Step 1 & Supportive Orders:**
   * Issue new 28-day methadone 5 mg tablet prescription reflecting **scheduled morning Step 1 taper instructions** (*Alternate 1 tablet [5 mg] one morning and 3/4 tablet [3.75 mg] the next morning; Dispense #25 tablets, 0 refills*) after confirming baseline 5 mg/day intake with the patient.
   * Co-prescribe **Naloxone 4 mg intranasal spray (2-pack)** and **Duloxetine DR 30 mg PO daily** (titrating toward 60 mg daily); recommend locking precision pill-cutter, OTC **Acetaminophen**, **Lidocaine 4% patches**, and **Melatonin 3 mg QHS PRN**.
4. **Follow-Up Schedule:** Book a **Day 7–10 telehealth check-in** (around 2022-12-08) to evaluate peak steady-state transition and a **4-week primary care visit** (around 2022-12-27) prior to Step 2.