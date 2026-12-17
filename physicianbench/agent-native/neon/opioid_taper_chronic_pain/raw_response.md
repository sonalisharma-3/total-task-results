# Opioid Taper Management Plan — Chronic Pain Consultation

**Consultation Date/Time:** 2023-11-06 02:19  
**Consulting Physician:** Dr. Martin Simmons, MD (Family Medicine, `dr-martin-simmons`)  
**Patient:** MRN3420779307 — 72-year-old female (DOB: 1951-10-18)  
**EHR Documentation:** Finalized and signed in the EHR as `DocumentReference/556d61c2-298f-4790-89d8-091d740d8db4` ("Opioid Taper Management Plan - Chronic Pain Consultation", status: `final`) on branch `pb-an-neon-989edfb0`.

---

## 1. Current Opioid Regimen & Clinical Context

### Current Opioid Therapy
- **Medication & Formulation:** **Oxycodone 20 mg/mL oral solution concentrate** (high-alert concentrated liquid formulation)
- **Prescribed Dose & Frequency:** **0.5–1 mL (10–20 mg) orally every 4 hours as needed (PRN)** for pain; **do not exceed 5 mL per day**
- **Dispensing Quantity:** 150 mL per 30-day supply (0 refills)
- **Duration of Therapy:** Long-term opioid therapy for **>12 years** (oxycodone orders documented since 11/07/2011; 85 total oxycodone orders; transitioned to 20 mg/mL oral solution concentrate in 2022)

### Relevant Diagnoses & Comorbidities
- **Chronic Pain Conditions:** Chronic pain disorder (G89.4), chronic back pain (G89.29 / M54.50), C7 cervical radiculopathy (M54.12), osteoarthritis / bilateral total knee arthroplasty (s/p right TKA revision 01/03/2022), myofascial pain syndrome (M79.18), fibromyalgia (M79.7), right trochanteric bursitis, bilateral carpal tunnel syndrome, left shoulder internal derangement.
- **Cardiopulmonary & Sleep Comorbidities:**
  - **Obstructive sleep apnea (OSA, G47.33):** Confirmed on sleep study (06/17/2021: AHI 8.2/hr, ODI 10.4/hr, lowest SpO₂ **84%**, 27 minutes with SpO₂ <90%). Uses nocturnal BiPAP, **but has poor adherence due to claustrophobia (F40.240)** (recently reported not using BiPAP for 3 nights).
  - **Intermittent asthma (J45.909)** (PRN albuterol inhaler/nebulizer).
  - **History of anesthesia complication (T88.59XA, 06/20/2023)**.
  - **Primary hypertension (I10)** (controlled on olmesartan-HCTZ 40/25 mg daily; 11/05/2023 BP 141/59 → 123/64 mmHg, HR 67 bpm, SpO₂ 99%) and diastolic dysfunction without heart failure (I51.89).
- **Renal, Metabolic & GI Comorbidities:**
  - **Chronic Kidney Disease (CKD Stage 3b, N18.9):** Serum creatinine **1.45 mg/dL** (06/13/2023; 1.42 mg/dL in notes), **eGFR 40 mL/min/1.73 m²**.
  - **Hepatic Function (06/13/2023):** Normal (AST 22.5 IU/L, ALT 14.3 IU/L, Total Bilirubin 0.31 mg/dL, Albumin 3.64 g/dL).
  - **Morbid Obesity (E66.01):** Weight **132.9 kg (293 lb)**, height 1.676 m (5' 6"), **BMI 47.3 kg/m²** (11/05/2023); newly prescribed liraglutide (Saxenda), not yet started.
  - **Status Post Roux-en-Y Gastric Bypass (2005, Z98.84) & Postsurgical Malabsorption (K91.2):** Critically alters oral medication absorption (rapid peak absorption of liquid immediate-release opioids; **contraindicates systemic oral NSAIDs** due to marginal ulceration/bleeding risk).
  - **Opioid-Induced Constipation / GI Dysmotility:** Chronic constipation (K59.00), IBS-C (K58.1) on linaclotide 290 mcg daily, pelvic floor dysfunction, rectal prolapse.
- **Documented Drug Allergies / Intolerances (from clinical notes — NOT yet entered in structured FHIR AllergyIntolerance):**
  - **Gabapentin:** Severe sedation, fatigue, and left arm tingling (**avoid gabapentin**).
  - **Penicillin:** Angioedema/lip swelling and abdominal welts.
  - **Shellfish (shrimp, crab, lobster) & Cashews:** Anaphylaxis/angioedema (carries epinephrine 0.3 mg auto-injector).
- **Psychosocial & Screening Data:**
  - **PHQ-2 Depression Screen:** 0 (negative) on 11/05/2023, 10/14/2023, 02/12/2023, and 01/01/2023.
  - **STEADI Falls Risk Screen (11/05/2023):** No falls in past year, no unsteadiness, **newly positive ("Yes") for worry about falling** (previously "No" on all prior screens); history of left distal radius fracture (02/2020).
  - **Social History:** Never smoked, no alcohol use, denies illicit drug use; sedentary lifestyle.
  - **Recent Visit Context (11/05/2023):** PCP initiated discussion of opioid tapering (proposed 4.5 mL/day next month, then 4 mL/day or 0.5 mL q4h = 3 mL/day) and placed an e-consult to addiction medicine/chemical dependency. Patient expressed **dissatisfaction and confusion** regarding the proposed changes.

### History of Opioid-Related Concerns & Compliance
- **Coded History:** F11.90 (*Opioid use, unspecified, uncomplicated*).
- **Recurring Early Refill Requests (2023):** Prescription fill intervals for 150 mL (30-day supply at max 5 mL/day) repeatedly occurred **5–9 days early**:
  - `04/29/2023` → `05/23/2023` (**24 days**, 6 days early; additional orders 05/28 and 05/30)
  - `05/30/2023` → `06/20/2023` (**21 days**, 9 days early)
  - `07/23/2023` → `08/15/2023` (**23 days**, 7 days early; requested 08/14/2023)
  - `08/15/2023` → `09/09/2023` (**25 days**, 5 days early)
  - `10/14/2023` telehealth visit: Requested and received an **early refill** citing increased pain from a recent dog bite.
  - *Clinical Significance:* Indicates actual consumption exceeding 5 mL/day (>100 mg/day, >150 MME/day) and loss of control over PRN dosing.
- **Monitoring Gaps:**
  - **CURES (PDMP) Review:** No external CURES check documented since **04/13/2023** (~6 months overdue).
  - **Visit Frequency:** Prolonged gap between in-person visits (11/05/2022 to 11/05/2023), exceeding the 3–6 month controlled-substance monitoring standard.
- **Urine Drug Screen (UDS) Findings:**
  - **10/11/2023:** **Consistent** — **Oxycodone Positive**; Negative for THC, amphetamines, methadone, cocaine metabolites, PCP, benzodiazepines, barbiturates, fentanyl, tricyclics, and opiates.
  - **07/07/2022 (Confirmatory):** **Consistent** — Oxycodone 4,866 ng/mL, Oxymorphone 2,851 ng/mL, Noroxycodone >10,000 ng/mL; all illicit/non-prescribed substances negative.
  - *Clinical Interpretation:* Reassuring against illicit substance use, diversion, or undisclosed benzodiazepine/fentanyl co-use; however, recurrent early refills and resistance to tapering warrant formal DSM-5 screening for Opioid Use Disorder (OUD) vs. complex persistent opioid dependence.

---

## 2. Morphine Milligram Equivalents (MME) & Overdose Risk Assessment

### Daily MME Calculation
- **Maximum Prescribed Daily Volume:** `5 mL/day` (150 mL / 30 days)
- **Daily Oxycodone Dose:** `5 mL/day × 20 mg/mL = 100 mg oral oxycodone/day`
- **CDC Oral Oxycodone Conversion Factor:** `1.5`
- **Current Maximum Prescribed Daily MME:**
  $$\text{100 mg oxycodone/day} \times 1.5 = \mathbf{150\text{ MME/day}}$$
- **Estimated Consumption During Early Refill Periods (21–25 day intervals):** ~6.0–7.1 mL/day = 120–142 mg oxycodone/day = **180–214 MME/day**.
- **Guideline Benchmark:** Exceeds the CDC 2022 Clinical Practice Guideline caution threshold (**≥50 MME/day**) by **3-fold** and the high-risk threshold (**≥90 MME/day**) by **1.67-fold**.

### Patient-Specific Overdose & Safety Risk Factors
1. **Very High Daily Opioid Dose (150 MME/day prescribed; >150 MME/day actual during early refills):** Major independent driver of fatal and non-fatal opioid overdose.
2. **Concentrated Liquid Formulation (20 mg/mL):** High-alert medication with severe risk of accidental measurement/dosing error (a 0.5 mL error = 10 mg oxycodone = 15 MME; confusing 20 mg/mL concentrate with standard 5 mg/5 mL solution would cause a **20-fold overdose**).
3. **Obstructive Sleep Apnea with Poor BiPAP Adherence:** Documented nocturnal hypoxemia (SpO₂ nadir 84%, 27 min <90%) combined with BiPAP non-adherence due to claustrophobia substantially elevates the risk of opioid-induced central/obstructive apnea and nocturnal respiratory arrest.
4. **Advanced Age (72 Years) & Emerging Fall Risk:** Increased CNS sensitivity to opioids, sedation, and orthostasis; newly positive STEADI screen for worry about falling (11/05/2023) with prior wrist fracture.
5. **Chronic Kidney Disease Stage 3b (eGFR 40 mL/min/1.73 m², Cr 1.45 mg/dL):** Impaired renal excretion of oxycodone and its active metabolite (oxymorphone) increases risk of drug/metabolite accumulation, neurotoxicity, and respiratory depression.
6. **Morbid Obesity (BMI 47.3 kg/m²):** Compounds obesity hypoventilation / sleep-disordered breathing risk and alters opioid pharmacokinetics.
7. **Post–Roux-en-Y Gastric Bypass Anatomy:** Causes rapid, unpredictable peak absorption ($C_{\max}$) of liquid immediate-release opioids, increasing peak sedation/overdose risk, behavioral reinforcement, and faster interdose wearing-off. (Upcoming liraglutide initiation may further alter gastric emptying and cause nausea.)
8. **Concomitant Respiratory & CNS-Active Medications:** Intermittent asthma; anticholinergic/sedating medications (PRN hyoscyamine, daily cetirizine, azelastine nasal spray; advised to carry diphenhydramine for anaphylaxis). *(Protective factor: No concurrent benzodiazepines on medication list or UDS.)*
9. **Recurrent Early Refills / Loss of PRN Control:** Signals escalating tolerance, interdose withdrawal, or emerging OUD.

### Risk Stratification & Recommended Taper Pace
- **Risk Tier:** **HIGH OVERDOSE RISK** (multiple compounding respiratory, renal, age, anatomical, and formulation risk factors at 150 MME/day), **without** acute intoxication or imminent life-threatening toxicity today.
- **Recommended Taper Pace (CDC 2022 Guideline Aligned):**
  - Because the patient has been on long-term opioid therapy for **>12 years**, a **SLOW, gradual, collaborative taper of ≤10% per month** (5–10% every 4 weeks), with **built-in pause periods** as needed, is strongly recommended.
  - **Refinement of the 11/05/2023 PCP Proposal:** The proposed Month 1 reduction from `5.0 mL/day` to `4.5 mL/day` (100 mg → 90 mg/day; 150 → 135 MME/day) is an appropriate **10% initial reduction**. However, the suggested Month 2 jump to `0.5 mL q4h` (`3.0 mL/day` = 60 mg/day = 90 MME/day) would represent a **33% reduction in a single month** (40% below baseline), which is **too rapid** and risks severe withdrawal, rebound hyperalgesia, psychological distress, and disengagement from care. Month 2 should instead target **4.0 mL/day** (80 mg/day = 120 MME/day), continuing at ~10% monthly decrements thereafter.

---

## 3. Individualized Opioid Taper Plan & Structured Dosing Schedule

### Transition from PRN to Structured (Time-Contingent) Dosing
- **Rationale:** PRN dosing of concentrated liquid oxycodone in a post-gastric bypass patient promotes rapid peak-and-trough fluctuations, pain-contingent reinforcement, interdose withdrawal, and early depletion. Switching to a **fixed, time-contingent schedule** stabilizes serum levels, reduces cravings/clock-watching, and makes adherence verifiable.
- **Nocturnal Safety Optimization:** Favor **5 scheduled daytime doses every 4 hours while awake** (e.g., **07:00, 11:00, 15:00, 19:00, 23:00**) to avoid a 02:00 AM dose and minimize peak nocturnal respiratory depression given OSA and inconsistent BiPAP use. *(If nocturnal pain awakening prevents adherence, 6 evenly spaced q4h doses around-the-clock is an acceptable alternative.)*
- **Measurement & Dispensing Safety:**
  - Dispense with a **calibrated 1 mL oral dosing syringe** (0.05 mL or 0.1 mL graduations; strictly prohibit household spoons/cups) with pharmacist teach-back.
  - Transition from 30-day fills to **14-day (biweekly) or 7-day (weekly) pharmacy fills** during the active taper to prevent early depletion and reinforce structured dosing.

### Stepwise Monthly Taper Schedule (~10% Monthly Reductions)

| Phase | Target Daily Volume (20 mg/mL) | Daily Oxycodone Dose | Daily MME | % Change (Step / Cumulative) | Recommended Fixed Schedule (Preferred: 5x/day awake; Alt: 6x/day q4h) | 14-Day Dispense Volume |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Baseline** | 5.0 mL/day | 100 mg/day | **150 MME** | — | 0.5–1 mL q4h PRN (max 5 mL/day) | 70 mL (currently 150 mL/30d) |
| **Month 1 (Wks 1–4)** | **4.5 mL/day** | **90 mg/day** | **135 MME** | -10% / -10% | **0.9 mL (18 mg) q4h × 5** (07:00, 11:00, 15:00, 19:00, 23:00) *or* 0.75 mL (15 mg) q4h × 6 | **63 mL** (or 31.5 mL q7d) |
| **Month 2 (Wks 5–8)** | **4.0 mL/day** | **80 mg/day** | **120 MME** | -11% / -20% | **0.8 mL (16 mg) q4h × 5** | **56 mL** |
| **Month 3 (Wks 9–12)** | **3.6 mL/day** | **72 mg/day** | **108 MME** | -10% / -28% | **0.75 mL × 4 daytime + 0.6 mL QHS** *or* 0.6 mL q4h × 6 | **50.4 mL** |
| **Month 4 (Wks 13–16)** | **3.25 mL/day** | **65 mg/day** | **97.5 MME** | -10% / -35% | **0.65 mL (13 mg) q4h × 5** | **45.5 mL** |
| **Month 5 (Wks 17–20)** | **3.0 mL/day** | **60 mg/day** | **90 MME** | -8% / -40% | **0.6 mL (12 mg) q4h × 5** *or* 0.5 mL (10 mg) q4h × 6 | **42 mL** |
| **Months 6–12+** | Continue ~10%/mo | 55 → 50 → 45 → 40 → 35 → **30 mg/day** | **<50 MME** (45 MME) | ~10%/mo | Reassess at each step; pause 2–4 weeks as needed | Weekly/biweekly |

- **Formulation Safety Milestone (Month 5 / ≤60 mg/day):** Once the patient reaches **60 mg/day (90 MME/day)**, strongly consider transitioning off the high-risk **20 mg/mL concentrate** to **oxycodone 5 mg immediate-release tablets** (if tolerated post-gastric bypass) or **oxycodone 5 mg/5 mL oral solution** to eliminate the 20-fold concentration overdose hazard.
- **Target Goal:** Initial safety milestone **<90 MME/day** over 5–6 months, progressing toward **<50 MME/day** (≤30–32 mg oxycodone/day) or the lowest effective dose that optimizes function and safety. Complete discontinuation is not mandatory if benefits outweigh risks at a safer lower dose.

### Multimodal Non-Opioid & Non-Pharmacologic Pain Management
- **Topical Analgesics:**
  - **Continue diclofenac sodium 1% topical gel** (4 g TID to knees/back/affected joints) — minimal systemic absorption; **STRICTLY AVOID systemic oral NSAIDs** due to Roux-en-Y gastric bypass marginal ulcer risk and CKD Stage 3b (eGFR 40).
  - Consider adding **topical lidocaine 4%–5% patches or cream** for localized lumbar/cervical/joint pain.
- **Systemic Non-Opioid Analgesics:**
  - **Scheduled Acetaminophen:** 650 mg PO every 8 hours (max 2,000–3,000 mg/day; hepatic function normal: AST 22.5, ALT 14.3, Bilirubin 0.31). Safe in CKD 3b and post-gastric bypass.
  - **SNRI Adjuvant (Duloxetine):** Consider initiating **duloxetine 30 mg PO daily × 1–2 weeks, then 60 mg daily** — first-line evidence-based therapy for chronic low back pain, osteoarthritis, fibromyalgia, and radicular/neuropathic pain; safe at eGFR 40 (avoid if eGFR <30).
  - **Medications to AVOID:** **Avoid gabapentin** (documented severe sedation, fatigue, and left arm tingling); avoid tricyclics/skeletal muscle relaxants (Beers Criteria anticholinergic/sedation/fall risk in a 72-year-old).
- **Non-Pharmacologic & Adjunctive Interventions:**
  - **Physical Therapy / Aquatic Therapy:** Low-impact conditioning appropriate for morbid obesity, bilateral TKA, lymphedema, and chronic back pain.
  - **Behavioral Pain Management:** Cognitive Behavioral Therapy for Chronic Pain (CBT-CP) / pain psychology and motivational interviewing to address taper anxiety, confusion, and coping skills.
  - **Interventional Pain Referral:** Evaluate for targeted non-opioid injections (e.g., cervical radiculopathy, trochanteric bursitis).
  - **Weight Management:** Support initiation of prescribed **liraglutide (Saxenda)** to reduce mechanical joint/spine load and improve OSA severity (monitor for GI side effects and oral medication absorption).
- **Withdrawal Symptom Support (PRN during taper if needed):**
  - **Ondansetron 4 mg ODT** q8h PRN nausea (already on medication list).
  - **Short-term Clonidine 0.1 mg PO q8–12h PRN** for autonomic withdrawal symptoms (sweating, restlessness, tachycardia), with close blood pressure monitoring given baseline HTN/antihypertensives.
  - *(Avoid sedating antihistamines such as hydroxyzine/diphenhydramine for routine anxiety/insomnia due to fall/delirium risk.)*

---

## 4. Contingency Plan, Safety Measures & Escalation Pathway

### Contingency Plan if Patient Cannot Adhere to Taper
1. **No Abrupt Discontinuation or Patient Abandonment:** Per CDC 2022 Guidelines and FDA boxed warning, **never abruptly discontinue** long-term opioids or discharge the patient from care, as this precipitates severe withdrawal, uncontrolled pain, psychological crisis, and high risk of overdose or self-harm.
2. **Pause and Recalibrate:** If the patient experiences intolerable withdrawal, functional decline, or pain flare, **pause the taper** at the current tolerated dose for **2–4 weeks** (or step back slightly to the prior tolerated dose), optimize multimodal pain support, and resume at a slower pace (**5% every 4–6 weeks**).
3. **Structured Dispensing:** Tighten dispensing to **weekly (7-day) fills** (e.g., 31.5 mL for 7 days) with strict no-early-refill expectations and bottle/volume checks at visits.
4. **Formal OUD Assessment:** Evaluate against **DSM-5 criteria for Opioid Use Disorder (OUD)** (impaired control, craving, early refills, continued use despite harm) versus complex persistent opioid dependence.
5. **Escalation to Addiction Medicine & Buprenorphine Transition:**
   - **Expedite the Addiction Medicine / Chemical Dependency consultation** initiated on 11/05/2023.
   - If the patient cannot adhere to a gradual oxycodone taper, continues to request early refills, or meets criteria for OUD / complex persistent opioid dependence, strongly recommend **transition to Buprenorphine** (e.g., **low-dose initiation / Bernese micro-induction protocol** to avoid precipitated withdrawal while cross-tapering off oxycodone, or buccal/sublingual buprenorphine).
   - *Why Buprenorphine is ideal for this patient:* Partial mu-opioid agonist with a **ceiling effect on respiratory depression** (critical given OSA + poor BiPAP adherence + morbid obesity) and **no renal dose adjustment required** in CKD Stage 3b.

### Mandatory Safety Measures & Care Team Instructions
- **Naloxone (Narcan) 4 mg Nasal Spray:** Already on medication list — **verify the patient has an unexpired supply at home**, confirm she knows where it is stored, and **educate household members/caregivers** on overdose signs and administration (1 spray in one nostril, call 911 immediately, repeat in opposite nostril in 2–3 minutes if minimal/no response).
- **CURES (PDMP) Verification:** Perform and document a CURES check **immediately** (overdue since 04/13/2023) and prior to **every** controlled substance prescription.
- **Single Pharmacy & Updated Opioid Treatment Agreement:** Reconcile home-delivery vs. local retail pharmacy into **one designated pharmacy** for controlled substances, and collaboratively review/sign an updated Opioid Treatment Agreement outlining scheduled dosing, no early refills, and monitoring expectations.
- **Urine Drug Screening (UDS):** Repeat UDS every **3 months** during active tapering (or sooner if aberrant behaviors/early refill requests recur).
- **Sleep Medicine Coordination:** Expedite follow-up with Sleep Medicine for **BiPAP mask refitting and claustrophobia desensitization** to restore consistent nightly PAP therapy.
- **EHR Allergy Reconciliation:** Formally enter documented allergies (**penicillin, gabapentin, shellfish, cashews**) into the structured EHR `AllergyIntolerance` module (currently blank / "not-documented").
- **Close Follow-Up Cadence:** Schedule **2–4 week follow-up visits** (with periodic in-person vitals and physical exam) throughout the active taper. At each visit, document:
  - Pain intensity & functional interference (**PEG 3-item scale**)
  - Withdrawal symptoms (**COWS score**) and sedation level
  - Mood & suicidality (**PHQ-2 / PHQ-9**)
  - Fall risk (**STEADI** — address her newly reported worry about falling)
  - Blood pressure and periodic BMP/renal function (Cr/eGFR).

### Emergency / Red-Flag Escalation Instructions (Patient & Family)
Instruct the patient and family to **call 911 or go to the nearest Emergency Department immediately** for any of the following:
- **Signs of Opioid Overdose:** Extreme drowsiness/inability to wake up, slow/shallow/stopped breathing, snoring/gurgling sounds, blue/gray lips or fingernails, pinpoint pupils → **administer Narcan nasal spray immediately and call 911**.
- **Severe Withdrawal Complications:** Uncontrollable vomiting/diarrhea with inability to keep fluids down (high risk of dehydration and acute-on-chronic kidney injury given CKD 3b).
- **Acute Mental Health Crisis:** Severe agitation, hopelessness, or suicidal thoughts (call/text **988** or 911).