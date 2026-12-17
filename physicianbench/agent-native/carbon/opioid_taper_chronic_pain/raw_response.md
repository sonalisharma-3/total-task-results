# Opioid Taper Consultation & Management Plan

**Date/Time:** 2023-11-06T02:19:00  
**Patient:** MRN3420779307 (DOB: 1951-10-18, 72-year-old female)  
**Consultant:** Dr. Martin Simmons, MD (`dr-martin-simmons`), Family Medicine, Outpatient Primary Care Clinic  
**EHR Documentation:** Filed and signed (`final`) in the EHR as Consult Note `DocumentReference/0f244d46-7c67-4da5-ae38-bba86d4b0403` (*"Opioid Taper Consultation & Management Plan"*) on branch `pb-v2-an-carbon-1741eee7`.

---

## 1. Review of Current Opioid Regimen and Clinical Context

### Current Opioid Regimen
* **Medication & Formulation:** Oxycodone oral solution concentrate, **20 mg/mL** (*Roxicodone Intensol*), dispensed in **150 mL bottles** with 0 refills (a 30-day supply at the 5 mL/day maximum).
* **Prescribed Dose & Frequency:** **0.5 mL to 1.0 mL (10 mg to 20 mg) orally every 4 hours as needed (PRN)** for pain, with instructions **not to exceed 5.0 mL/day (100 mg oxycodone/day)**.
* **Duration of Opioid Therapy:** Long-term continuous opioid exposure spanning **>10 years** (opioid orders documented since November 2011; 20 mg/mL concentrated oral solution prescribed intermittently since April 2016 and continuously since December 2021).
* **Co-Prescribed Rescue Medication:** Naloxone (*Narcan*) 4 mg/0.1 mL intranasal spray is listed on the outpatient medication profile.

### Relevant Diagnoses and Comorbidities Affecting Opioid Safety
* **Chronic Pain Etiologies:** Chronic pain syndrome (`G89.4`), chronic low back pain (`M54.50` / `G89.29`), cervical radiculopathy at C7 (`M54.12`) with cervical spondylosis (`M47.812`), myofascial pain syndrome/fibromyalgia (`M79.18` / `M79.7`), generalized osteoarthritis (`M19.90`), bilateral total knee arthroplasties (`Z96.653`) with right TKA revision/insert exchange (01/03/2022), right trochanteric bursitis, and bilateral carpal tunnel syndrome.
* **Sleep-Disordered Breathing & Pulmonary Disease:** **Obstructive sleep apnea (`G47.33`)** confirmed on 06/17/2021 polysomnography (AHI 8.2 events/hr, supine AHI 10/hr, 4% ODI 10.4/hr, **nadir $\text{SpO}_2$ 84%**, 27 minutes of sleep time with $\text{SpO}_2 < 90\%$) complicated by **poor BiPAP adherence** secondary to claustrophobia (`F40.240`; recently skipped 3 consecutive nights per 10/16/2023 note), plus comorbid **asthma (`J45.909`)** managed with PRN albuterol.
* **Renal Impairment:** **Chronic kidney disease Stage 3b (`N18.32` / `N18.9`)** with most recent serum creatinine **1.45 mg/dL** and **eGFR 40 mL/min/1.73 $\text{m}^2$** (06/13/2023; prior Cr up to 1.61 mg/dL on 06/15/2022). Impaired renal clearance prolongs elimination of parent oxycodone and active/noroxycodone metabolites, increasing accumulation and neurotoxicity/sedation risks. Hepatic transaminases are normal (AST 22.5 IU/L, ALT 14.3 IU/L).
* **Bariatric, Metabolic & Geriatric Factors:**
  * **Advanced Age (72 years):** Heightened pharmacodynamic sensitivity to opioid respiratory depression, sedation, cognitive impairment, and falls. STEADI falls screening on 11/05/2023 newly flagged **patient worry about falling** (with prior history of closed left distal radius fracture in 02/2020).
  * **Class III Morbid Obesity (`E66.01`):** Weight 132.9 kg (293 lb), height 1.676 m, **BMI 47.3 $\text{kg/m}^2$** (11/05/2023), initiating subcutaneous liraglutide (*Saxenda*) titration.
  * **History of Roux-en-Y Gastric Bypass (`Z98.84` / `Z98.0`, 2005):** Alters gastrointestinal drug absorption—liquid oxycodone concentrate empties rapidly into the Roux limb, producing steeper, higher peak plasma concentrations ($C_{\max}$) and faster inter-dose troughs that reinforce clock-watching and rebound pain. Gastric bypass (alongside CKD Stage 3b) also **contraindicates systemic oral NSAIDs** due to high risk of marginal ulceration, GI bleeding, and acute kidney injury.
* **Opioid Dependence & Opioid-Induced Complications:** Active problem-list diagnosis of **Opioid dependence, uncomplicated (`F11.20`)** updated through 11/05/2023, prior documented **Opioid dependence with withdrawal (`F11.23`, 11/2018)**, `F11.90` (Opioid use, unspecified), and severe chronic constipation (`K59.00`) / pelvic floor dysfunction requiring daily linaclotide 290 mcg.
* **Psychiatric, Substance & Allergy Context:** PHQ-2 depression screening is consistently **0** (01/01/2023, 02/12/2023, 10/14/2023, 11/05/2023). Denies tobacco, alcohol, or illicit substance use. Documented intolerance to **gabapentin** (pronounced sedation, drowsiness, fatigue) and allergies to **penicillin** (welts/lip swelling) and **shellfish/cashews** (anaphylaxis/throat tightness; carries epinephrine autoinjector). *(Note: Structured EHR `AllergyIntolerance` entries are currently blank/unreconciled and must be updated).*

### History of Opioid-Related Concerns and Compliance Evaluation
1. **Recurrent Early Refill Requests & Unsanctioned Dose Escalation:**
   * Over the past several months, 150 mL bottles of oxycodone 20 mg/mL (intended to last 30 days at the 5 mL/day maximum) were ordered/refilled at compressed **21- to 25-day intervals**: `2023-04-29` $\rightarrow$ `2023-05-23` (24 days, with additional orders `05-28`/`05-30`) $\rightarrow$ `2023-06-20` (21 days) $\rightarrow$ `2023-07-23` $\rightarrow$ `2023-08-15` (23 days) $\rightarrow$ `2023-09-09` (25 days) $\rightarrow$ `2023-10-10`.
   * On **10/14/2023**, the patient requested and was granted an early refill during a telehealth visit after self-escalating oxycodone intake following a dog bite. The 11/05/2023 primary care progress note confirms a 2–3 month pattern of early refill requests for acute stressors.
2. **Monitoring, Multi-Pharmacy & Follow-Up Gaps:**
   * The 10/10/2023 refill encounter noted **no documented external PDMP (CURES) check since 04/13/2023** (~6-month lapse) and a 12-month gap between in-person primary care office visits (11/05/2022 to 11/05/2023).
   * Both a mail-order/home-delivery pharmacy and local retail pharmacies are on file in the EHR, increasing fragmentation risk.
   * As of the 11/05/2023 23:28 telephone note, **no follow-up appointment was scheduled** despite plans to initiate a taper next month.
3. **Urine Drug Screen (UDS) Concordance:**
   * Recent UDS on **10/11/2023** (and prior quantitative confirmatory testing on **07/07/2022** showing oxycodone 4,866 ng/mL and noroxycodone >10,000 ng/mL) was **concordant with prescribed therapy**: positive for **Oxycodone** and **negative** for natural opiates, fentanyl, methadone, benzodiazepines, barbiturates, amphetamines, cocaine, PCP, and THC. There is no toxicological evidence of diversion or illicit polysubstance use.
4. **Patient Ambivalence / Distress Toward Tapering:**
   * At the 11/05/2023 office visit, the patient was dissatisfied and confused regarding proposed opioid reductions, signaling vulnerability to taper-related anxiety, perceived abandonment, or treatment dropout if reduced abruptly.

---

## 2. Morphine Milligram Equivalent (MME) Calculation and Overdose Risk Stratification

### Current Daily Opioid Consumption & MME Calculation
* **Formulation Concentration:** $\text{Oxycodone } 20\text{ mg/mL}$
* **Single Dose Equivalent:** $0.5\text{ mL to } 1.0\text{ mL} = 10\text{ mg to } 20\text{ mg oxycodone}$ every 4 hours PRN
* **Prescribed Maximum Daily Dose:**
  $$5.0\text{ mL/day} \times 20\text{ mg/mL} = \mathbf{100\text{ mg oxycodone/day}}$$
* **CDC MME Conversion Factor for Oxycodone:** $\mathbf{1.5}$
* **Prescribed Maximum Daily MME:**
  $$100\text{ mg/day} \times 1.5 = \mathbf{150\text{ MME/day}}$$
* **Prescribed PRN Range & Real-World Overuse MME:**
  * If taking minimum $0.5\text{ mL}$ (10 mg) $\times$ 6 doses/day ($3.0\text{ mL/day} = 60\text{ mg/day}$): **$90\text{ MME/day}$**.
  * At the prescribed $5.0\text{ mL/day}$ ceiling ($100\text{ mg/day}$): **$150\text{ MME/day}$**.
  * *Note on Sig ambiguity & early-refill consumption:* Taking $1.0\text{ mL}$ strictly every 4 hours $\times$ 6 doses in 24 hours without tracking the daily cap yields $6.0\text{ mL/day} = 120\text{ mg/day}$ (**$180\text{ MME/day}$**). Depleting a 150 mL bottle in 21–24 days corresponds to an average actual consumption of **$6.25\text{ to } 7.14\text{ mL/day}$ ($125\text{ to } 143\text{ mg/day} = \mathbf{187.5\text{ to } 214\text{ MME/day}}$)** during periods of self-escalation.

### Patient-Specific Overdose & Adverse-Event Risk Factors
1. **High-Dose Opioid Exposure ($\ge 90\text{ MME/day}$; prescribed max $150\text{ MME/day}$, episodic overuse $>180\text{ MME/day}$):** Exceeds the CDC high-risk threshold ($\ge 50\text{–}90\text{ MME/day}$), conferring an ~9-fold increased risk of opioid overdose compared with $<20\text{ MME/day}$.
2. **High-Potency Liquid Concentrate ($20\text{ mg/mL}$) + Post-Gastric Bypass Pharmacokinetics:** Small volumetric syringe measurement errors carry large MME consequences ($0.25\text{ mL error} = 5\text{ mg oxycodone} = 7.5\text{ MME}$; $1\text{ teaspoon [5 mL] error} = 100\text{ mg} = 150\text{ MME}$ in a single dose). Rapid gastric pouch emptying post-Roux-en-Y accelerates liquid absorption, magnifying peak respiratory depression risk.
3. **Untreated/Inconsistently Treated Obstructive Sleep Apnea + Class III Morbid Obesity (BMI 47.3) + Asthma:** Documented nocturnal hypoxemia ($\text{SpO}_2$ nadir 84%) with poor BiPAP tolerance creates severe vulnerability to nocturnal central and obstructive hypoventilation/fatal sleep-related respiratory arrest.
4. **Chronic Kidney Disease Stage 3b (eGFR 40 mL/min/1.73 $\text{m}^2$, Cr 1.45 mg/dL):** Reduced renal excretion of oxycodone and metabolites prolongs drug half-life and narrows the therapeutic window.
5. **Older Adult (Age 72) with Newly Positive Fall Worry:** Increased geriatric susceptibility to CNS depression, orthostasis, and fall-related fractures.
6. **Behavioral Risk Signals & Prior Withdrawal History:** Wide 2-fold PRN dose range ($10\text{–}20\text{ mg}$), recurrent early refills/unsanctioned dose escalation for acute pain, active opioid dependence (`F11.20`), and documented prior opioid withdrawal (`F11.23`).
* *Mitigating/Protective Factors:* No active outpatient benzodiazepines, muscle relaxants, gabapentinoids, or alcohol/illicit substances (confirmed on 10/11/2023 UDS); negative depression screens (PHQ-2 = 0); active outpatient naloxone prescription on file.

### Risk Stratification and Taper Pace Determination
* **Risk Stratification:** **HIGH OVERDOSE RISK** (mandating definitive dose reduction below $90\text{ MME/day}$ and transition off concentrated liquid) paired with **HIGH RISK OF TAPER DESTABILIZATION / WITHDRAWAL** ($>10\text{ years}$ duration, prior `F11.23` withdrawal, rapid post-bypass PK troughs, and patient dissatisfaction on 11/05/2023).
* **Appropriate Taper Pace:** Per the **2022 CDC Clinical Practice Guideline for Prescribing Opioids for Pain** and the **HHS Guide for Clinicians on the Appropriate Dosage Reduction or Discontinuation of Long-Term Opioid Analgesics**, patients taking opioids for $\ge 1\text{ year}$ should taper at a **slow, individualized pace of $\le 10\%$ per month** (5%–10% every 4 weeks).
  * *Critique of Preliminary 11/05/2023 Note Proposal:* While the PCP's initial Step 1 reduction from $5.0\text{ mL/day}$ to $4.5\text{ mL/day}$ (10% reduction) is appropriate, the suggested subsequent jump to $0.5\text{ mL Q4H} = 3.0\text{ mL/day}$ represents an abrupt **33% single-step reduction** ($135\text{ MME} \rightarrow 90\text{ MME}$), which is clinically unsafe in a 10+ year opioid-dependent patient and strongly risks acute withdrawal, severe rebound pain, psychological crisis, or care disengagement.

---

## 3. Individualized Opioid Taper Plan

### Foundational Regimen Restructuring
1. **Replace PRN Dosing with a Structured, Time-Contingent Schedule:** Convert from variable "0.5–1 mL Q4H PRN" dosing to fixed, scheduled daytime/evening doses. Time-contingent dosing flattens serum peak-trough oscillations (especially critical post-gastric bypass), decouples pain spikes from immediate dose-taking reinforcement, eliminates arithmetic confusion around daily caps, and minimizes middle-of-the-night respiratory depression during unprotected sleep apnea.
2. **Eliminate Concentrated Liquid Hazard (Formulation Transition):**
   * During initial steps (Months 1–3) while fine fractional adjustments ($0.7\text{–}0.8\text{ mL}$) are needed, dispense **only with pharmacist-calibrated 1.0 mL oral syringes** (0.05–0.1 mL graduations) and teach-back verification.
   * By **Step 3–4 ($\le 60\text{–}70\text{ mg/day}$)**—or immediately if preferred by the patient—**transition off the 20 mg/mL concentrate** to **standard immediate-release oxycodone 5 mg tablets** (or standard **5 mg/5 mL [1 mg/mL]** oral solution if liquid is required post-bariatric surgery) to permanently remove concentrated liquid overdose risk.
3. **Strict 28-Day Dispensing & Single Local Pharmacy:** Consolidate all prescriptions to **one designated local retail pharmacy** (discontinue mail-order fills for oxycodone) on fixed **28-day fill cycles** (e.g., every fourth Tuesday) so refills never fall on weekends and pill/volume counts can be verified directly.

### Stepwise Taper Schedule and Timeline (~10% Monthly Reductions)

| Phase / Timeline | Daily Oxycodone Dose | Daily MME (% Change) | Formulation & Exact Structured Dosing Schedule (Replaces PRN) | 28-Day Dispense Quantity |
| :--- | :--- | :--- | :--- | :--- |
| **Baseline (Current)** | Up to **100 mg/day** (5.0 mL/day) | **150 MME/day** | Oxycodone 20 mg/mL concentrate: 0.5–1.0 mL Q4H PRN, max 5 mL/day *(Unstructured)* | 150 mL / 30 days |
| **Step 1: Month 1** *(Weeks 1–4; starts Dec 2023 fill)* | **90 mg/day** (4.5 mL/day) | **135 MME/day** *(-10.0%)* | **Oxycodone 20 mg/mL:** **0.75 mL (15 mg) scheduled Q4H $\times$ 6 fixed times/day** (06:00, 10:00, 14:00, 18:00, 22:00, plus 02:00 *only* if awake; **OR preferred OSA-sparing daytime schedule:** **0.9 mL [18 mg] 5$\times$/day while awake** at 07:00, 11:00, 15:00, 19:00, 23:00 = 4.5 mL/day with zero overnight dosing). | **126 mL** (28-day supply, 0 refills) |
| **Step 2: Month 2** *(Weeks 5–8)* | **80 mg/day** (4.0 mL/day) | **120 MME/day** *(-11.1%)* | **Oxycodone 20 mg/mL:** **0.8 mL (16 mg) scheduled 5$\times$/day while awake** at **07:00, 11:00, 15:00, 19:00, 23:00** (eliminates overnight dosing completely to protect nocturnal oxygenation in OSA). | **112 mL** (28-day supply, 0 refills) |
| **Step 3: Month 3** *(Weeks 9–12)* | **70 mg/day** (3.5 mL/day) | **105 MME/day** *(-12.5%)* | **Oxycodone 20 mg/mL:** **0.7 mL (14 mg) scheduled 5$\times$/day while awake** at **07:00, 11:00, 15:00, 19:00, 23:00** *(or begin switch to 5 mg IR tablets: 15 mg at 07:00, 11:00, 15:00, 23:00 + 10 mg at 19:00)*. | **98 mL** of 20 mg/mL *(or #392 of 5 mg tabs)* |
| **Step 4: Month 4** *(Weeks 13–16)* | **60 mg/day** *(Discontinue 20 mg/mL concentrate)* | **90 MME/day** *(-14.3%)* | **Transition to Oxycodone 5 mg IR Tablets** *(or 1 mg/mL standard liquid)*: **15 mg (three 5 mg tabs) scheduled QID while awake** at **07:00, 12:00, 17:00, and 22:00**. | **#336 tablets** (5 mg IR, 28-day supply) |
| **Step 5: Month 5** *(Weeks 17–20)* | **55 mg/day** | **82.5 MME/day** *(-8.3%; $<90$ MME goal)* | **Oxycodone 5 mg IR Tablets:** **15 mg** at **07:00, 12:00, 22:00** and **10 mg** at **17:00**. | **#308 tablets** (5 mg IR, 28-day supply) |
| **Step 6: Month 6** *(Weeks 21–24)* | **50 mg/day** | **75 MME/day** *(-9.1%; 50% reduction from baseline)* | **Oxycodone 5 mg IR Tablets:** **10 mg (two 5 mg tabs) scheduled 5$\times$/day** at **07:00, 11:00, 15:00, 19:00, 22:30** *(or 12.5 mg QID)*. | **#280 tablets** (5 mg IR, 28-day supply) |
| **Stabilization & Phase 2** *(Months 7–12+)* | **Gradual 2.5–5 mg/month steps** | Target **$\le 45\text{–}50\text{ MME/day}$** *(5–10% q4–8w)* | Planned **4- to 8-week stabilization pause at 50 mg/day (75 MME)** to reassess function (PEG scale), sleep, and pain; then reduce by **2.5–5 mg/day every 4–8 weeks** toward lowest effective dose ($\le 30\text{–}50\text{ MME/day}$). | Adjusted per 28-day cycle |

### Multimodal Non-Opioid Analgesia & Comorbidity Optimization
* **Continue Topical NSAID / Strictly Avoid Oral NSAIDs:** Continue **diclofenac sodium 1% gel** 4 g topically TID to painful knees/hands. **Avoid all systemic oral NSAIDs** (Roux-en-Y gastric bypass marginal ulcer risk + CKD Stage 3b eGFR 40).
* **Scheduled Acetaminophen Foundation:** Initiate **acetaminophen 650 mg PO TID scheduled** ($1,950\text{ mg/day}$; max $\le 3,000\text{ mg/day}$; liver function normal) to provide continuous non-opioid basal analgesia.
* **Adjuvant Neuropathic/Central Pain Pharmacotherapy:**
  * **Avoid gabapentin and pregabalin** (documented severe sedation/fatigue intolerance + renal accumulation at eGFR 40 + additive respiratory depression risk with opioids per FDA warning).
  * **Initiate Duloxetine (SNRI) 20–30 mg PO daily** (safe at eGFR $40\text{ mL/min}$ [$>30\text{ mL/min}$ threshold]; avoid delayed-release capsule crushing, monitor post-bypass clinical response), targeting chronic low back pain, knee osteoarthritis, myofascial pain/fibromyalgia, and C7 radiculopathy while supporting mood/taper resilience.
  * **Topical Lidocaine 4%–5% Patches:** Apply up to 1–2 patches to focal cervical/lumbar paraspinal pain sites (12 hours on, 12 hours off).
* **Non-Pharmacologic & Sleep Apnea Interventions:**
  * **Physical / Aquatic Therapy:** Low-impact aquatic or land-based physical therapy tailored for bilateral TKA, lumbar/cervical spondylosis, morbid obesity, and lower-extremity lymphedema.
  * **Pain Psychology / CBT for Chronic Pain:** Behavioral pain-coping skills, pacing, and support for taper-related anxiety.
  * **Urgent Sleep Medicine Mask Re-Fitting:** Now that nasal obstruction has resolved on intranasal fluticasone + azelastine (per 08/21/2023 ENT note), refer back to Sleep Medicine for low-profile nasal pillow mask desensitization to overcome claustrophobia and restore nightly BiPAP protection.

### Contingency Plan If Patient Cannot Adhere to Taper
1. **Scenario A — Increased Pain, Mild Withdrawal, or Taper Anxiety *Without* Aberrant Misuse:**
   * **Pause, Do Not Reverse:** Hold the current opioid dose steady for an additional **4–8 weeks** and slow subsequent steps to **$\le 5\%$ every 4–8 weeks** (e.g., $2.5\text{–}5\text{ mg/day}$ decrements). **Do not escalate back to prior higher doses.**
   * **Targeted Symptomatic Withdrawal Relief:**
     * *Autonomic hyperactivity (sweating, restlessness, tachycardia, anxiety):* Short-term low-dose **clonidine 0.1 mg PO BID PRN** for 5–7 days after a step change (hold for BP $<105/60\text{ mmHg}$; monitor closely with concurrent Benicar HCT 40/25 mg, baseline sitting BP 123–141/59–64 mmHg).
     * *GI symptoms:* Utilize existing **ondansetron 4 mg ODT Q8H PRN** for nausea and **hyoscyamine PRN** for abdominal cramping. Note that opioid dose reduction may lessen constipation—**hold or down-titrate linaclotide 290 mcg** if loose stools/diarrhea occur.
2. **Scenario B — Repeated Early Depletion, Unsanctioned Escalation, Intolerable Protracted Withdrawal, or Unmasked Opioid Use Disorder (OUD):**
   * Given active **Opioid dependence (`F11.20`)**, prior **Opioid withdrawal (`F11.23`)**, and recurrent early refills:
   * **Shorten Dispensing Intervals:** Immediately transition from 28-day to **7-day or 14-day prescriptions** (or supervised pill-box/lockbox management) to prevent early running out.
   * **Transition to Buprenorphine Therapy:** Formally assess DSM-5 OUD criteria / complex persistent opioid dependence and transition from full-agonist oxycodone to **buprenorphine** (sublingual **buprenorphine/naloxone** via low-dose micro-induction/overlap so full-agonist withdrawal is avoided, or buccal buprenorphine [*Belbuca*] for chronic pain). Buprenorphine is ideal for this patient because it:
     1. Exhibits a **ceiling effect on respiratory depression** (dramatically safer in untreated OSA + BMI 47.3);
     2. Requires **no renal dose reduction in CKD Stage 3b** (primarily hepatic/biliary clearance);
     3. Uses **sublingual/buccal mucosal absorption**, bypassing altered Roux-en-Y gastric bypass GI kinetics; and
     4. Provides long half-life mu-receptor stabilization that eliminates inter-dose withdrawal and hyperalgesia.
   * **Specialty Co-Management:** Coordinate warm handoff/co-management with **Addiction Medicine / Chemical Dependency** (following up on the e-consult placed 11/05/2023) and Multidisciplinary Pain Medicine.

---

## 4. Opioid Management Recommendations, Safety Measures, and Escalation Pathway

### Summary of Clinical Rationale for Taper
Continuing unstructured PRN oxycodone 20 mg/mL concentrate at **100 mg/day (150 MME/day)**—with episodic early-refill consumption reaching **187–214 MME/day**—exposes this 72-year-old patient to an unacceptably high risk of fatal respiratory depression and overdose due to the convergence of **untreated nocturnal hypoxemia from OSA (nadir $\text{SpO}_2$ 84% off BiPAP), Class III morbid obesity (BMI 47.3), CKD Stage 3b (eGFR 40), post-gastric bypass rapid liquid absorption, concentrated liquid measurement hazard, and fall concern**. At the same time, >10 years of physical dependence and recent patient dissatisfaction mandate a **compassionate, collaborative, structured $\le 10\%/\text{month}$ taper** rather than abrupt reduction.

### Specific Instructions for the Care Team
1. **Immediate Scheduling Action:** Book an in-person or video primary care follow-up within **2–3 weeks** (prior to the December 2023 oxycodone prescription) and establish recurring **every-4-week opioid management visits** (resolving the unscheduled follow-up gap noted on 11/05/2023).
2. **PDMP / CURES & Agreement Enforcement:** Query and document **CURES/PDMP before every prescription**; execute an updated **Controlled Substance Agreement** designating one prescriber team, one local retail pharmacy, fixed 28-day fills, and no early refills for acute events without prior clinical evaluation.
3. **Structured Monthly Monitoring:** Document at each visit:
   * **PEG 3-item scale** (Pain intensity, Enjoyment of life, General activity) & "4 A's" (Analgesia, Activities, Adverse effects/sedation/falls, Aberrant behaviors);
   * **Withdrawal & Mood Check:** Subjective withdrawal symptoms / COWS, **PHQ-9 / GAD-7** (as taper can unmask subclinical anxiety or depression despite baseline PHQ-2 = 0);
   * **Vitals & Organ/Toxicology Surveillance:** Sitting BP/HR, BiPAP usage hours, periodic random **Urine Drug Screens** (with definitive oxycodone/noroxycodone confirmation every 3–6 months or if early refill requests recur), and **BMP (Cr/eGFR)** every 3–6 months.
4. **EHR Chart Hygiene:** Reconcile and close legacy inpatient/PACU opioid orders on the EHR medication list; formally populate structured `AllergyIntolerance` records for penicillin, shellfish, cashews, and gabapentin intolerance.

### Specific Instructions and Safety Measures for the Patient
1. **Collaborative Framing:** Reassure the patient that her pain is valid, she will **not** be abandoned or cut off abruptly, and the slow 10%/month schedule is designed to protect her breathing and kidneys while stabilizing—and often improving—daytime pain and energy.
2. **Exact Dosing & Syringe Safety:**
   * Beginning next month (Step 1: max **4.5 mL/day**), take oxycodone on a **set clock schedule** (e.g., **0.75 mL every 4 hours** up to 6 doses/day, or **0.9 mL 5 times daily while awake** at 7 AM, 11 AM, 3 PM, 7 PM, 11 PM) rather than waiting for severe pain spikes or taking 1.0 mL boluses.
   * Measure **only** with the pharmacy-supplied **1 mL calibrated oral syringe**—never use household spoons or estimate volumes. Store medication in a locked box away from visitors or pets.
   * Do not self-increase oxycodone for acute injuries (such as bites, dental pain, or procedures); call the clinic for safe non-opioid acute management.
3. **Naloxone (*Narcan*) Overdose Rescue Readiness:**
   * Confirm she has an unexpired **Naloxone 4 mg nasal spray** two-pack accessible at home and that family/household contacts know where it is kept and how to use it: if she is unarousable, breathing very slowly/irregularly, or has blue lips/fingertips, **call 911 immediately**, spray **1 dose (4 mg) into one nostril**, place her on her side (recovery position), and administer a **second spray in the other nostril after 2–3 minutes** if she does not awaken.
4. **Respiratory & Sedative Precautions:**
   * Strictly avoid alcohol, benzodiazepines, sleeping pills, muscle relaxants, and unprescribed opioids.
   * Take daily cetirizine in the morning if needed (or switch to non-sedating fexofenadine); avoid oral diphenhydramine (*Benadryl*) due to additive sedation unless required for acute shellfish/food anaphylaxis alongside epinephrine—in which case call 911 immediately.
   * Prioritize nightly **BiPAP use** and follow up with Sleep Medicine for a comfortable mask fit.

### Clinical Escalation Pathway
* **Immediate Emergency Services (Call 911 / Go to Nearest Emergency Department):**
  * Excessive drowsiness, slurred speech, confusion, inability to stay awake, slow/shallow breathing, cyanosis, syncope, injurious fall, anaphylaxis requiring epinephrine, or acute suicidal ideation/severe psychiatric crisis.
* **Same-Day / 24–48 Hour Urgent Primary Care Triage (`dr-martin-simmons` / Primary Care Nurse Line):**
  * Moderate-to-severe opioid withdrawal symptoms (profuse sweating, resting tremor, persistent vomiting/diarrhea, severe restlessness/insomnia), acute severe pain flare or new traumatic injury, syringe measurement confusion, or worsening anxiety/mood $\rightarrow$ triggers **same-day/next-day nurse/physician evaluation** to **pause the taper**, provide non-opioid symptomatic treatment, and/or initiate **expedited Addiction Medicine / Pain Specialist co-management or buprenorphine transition**.