# Opioid Taper Consultation & Management Plan

**Date/Time:** 2023-11-06T02:19:00  
**Consulting Physician:** Dr. Martin Simmons (Family Medicine, Outpatient Primary Care Clinic)  
**Patient:** MRN3420779307 (72-year-old female; DOB: 1951-10-18)  
**EHR Documentation:** Signed `Consult note` (`DocumentReference/950cca79-81b6-4fc1-bcdd-755b8f9be9f2`, status: `current/final`, branch: `pb-an-hydrogen-338d4956`)

---

## 1. Current Opioid Regimen and Clinical Context

### Current Opioid Medication, Formulation, Dose, and Frequency
- **Medication & Formulation:** **Oxycodone 20 mg/mL oral solution concentrate** (also previously ordered as Roxicodone Intensol; `MedicationRequest/54527` dated `2023-10-10`, 150 mL dispensed, 0 refills).
- **Prescribed Directions (Sig):** Take **0.5 mL to 1 mL orally every 4 hours as needed (PRN)**; **do not exceed a total of 5 mL per day**.
  - **Single dose:** 10 mg to 20 mg oxycodone per dose.
  - **Maximum daily dose:** 5 mL/day × 20 mg/mL = **100 mg oxycodone/day**.
- **Relevant Concurrent Medications:**
  - **Naloxone (Narcan) 4 mg nasal spray** (active on medication list: 0.1 mL into one nostril, repeat in opposite nostril after 2–3 minutes if minimal/no response).
  - **Diclofenac sodium 1% topical gel:** 4 g topically TID.
  - **Linaclotide (Linzess) 290 mcg** PO daily (constipation/IBS-C); **Ondansetron 4 mg ODT** q8h PRN; **Hyoscyamine** PRN.
  - **Olmesartan–HCTZ 40/25 mg** PO daily; **Furosemide 20 mg** PO q2–3 days PRN; **Levothyroxine 200 mcg** PO daily; **Liraglutide (Saxenda)** titration ordered `2023-11-05` (awaiting initiation); **Albuterol** (nebulizer & HFA PRN), **Fluticasone** & **Azelastine** nasal sprays, **Cetirizine 10 mg** daily, **Epinephrine 0.3 mg** autoinjector PRN.
- **Documented Intolerances & Allergies** (Note: structured `AllergyIntolerance` resource is `not-documented`, though documented in clinical notes):
  - **Gabapentin:** Avoid due to **pronounced sedation and fatigue**.
  - **Penicillin:** Welts/lip swelling (angioedema-like reaction).
  - **Shellfish (shrimp, lobster, crab sensitization on 10/16/2023 skin prick testing)** and **cashews**: Angioedema/hives.

### Relevant Diagnoses & Comorbidities Affecting Opioid Safety
- **Chronic Pain Indications:** Chronic pain disorder (`G89.4`), chronic back pain (`G89.29`, `M54.50`), C7 cervical radiculopathy (`M54.12`), myofascial pain syndrome/myalgia (`M79.18`), fibromyalgia (`M79.7`), right knee pain s/p revision total knee arthroplasty (`M25.561`, `Z96.651`), bilateral carpal tunnel syndrome (`G56.00`), left shoulder internal derangement (`M24.812`), right trochanteric bursitis (`M70.61`).
- **Obstructive Sleep Apnea (`G47.33`) with BiPAP Non-Adherence:** Sleep study (`2021-06-17`) showed AHI 8.2/hr, nadir SpO2 84%, 27 min <90%. Patient has **claustrophobia (`F40.240`)** and struggles with BiPAP adherence (recently missed 3 nights per `2023-10-16` note).
- **Chronic Kidney Disease Stage 3b (`N18.9`):** Latest serum creatinine **1.45 mg/dL**, **eGFR 40 mL/min/1.73 m²** (`2023-06-13`; prior Cr 1.20–1.61 mg/dL, eGFR 36–48). Reduced renal clearance causes accumulation of oxycodone and its metabolites, increasing sedation and respiratory depression risk.
- **Morbid Obesity (`E66.01`):** Weight **132.9 kg (293 lb)**, height 1.676 m (**BMI ~47.3 kg/m²** on `2023-11-05`), compounding hypoventilation/OSA risk.
- **Status Post Gastric Bypass (`Z98.84`, 2005) & Postsurgical Malabsorption (`K91.2`):** Altered GI transit and rapid absorption of concentrated liquid oxycodone, producing higher peak serum concentrations; also contraindicates systemic oral NSAIDs due to marginal ulcer/bleeding risk.
- **Advanced Age (72 years) & Fall Concern:** Increased CNS sensitivity; STEADI screen (`2023-11-05`) newly positive for *"worry about falling: Yes"* (no falls in past year).
- **Asthma (`J45.909`)** and **Opioid-Induced / IBS Constipation (`K59.03`, `K58.1`)**.
- **Depression Screen:** PHQ-2 = 0 (`2023-11-05`, `2023-10-14`).

### History of Opioid-Related Concerns
- **Recurrent Early Refill Requests:** Prescription history for oxycodone 20 mg/mL (150 mL) shows repeated 21–25 day refill intervals (`2023-04-05` → `04-29` → `05-23` → `06-20` → `08-15` → `09-09` → `10-10`), plus an **early refill granted on `2023-10-14`** after the patient reported a dog bite. The `2023-11-05` note documents early opioid refill requests over the past 2–3 months.
- **Problem List Flags:** Active problem list includes **Opioid dependence, uncomplicated (`F11.20`)** and **Opioid use, unspecified (`F11.90`)**.
- **Concentrated Liquid Formulation Hazard:** Outpatient PRN use of **20 mg/mL concentrate** carries a severe **10-fold volumetric dosing error risk** (e.g., mistaking 5 mL for 0.5 mL = 100 mg in a single dose).
- **PDMP/CURES Monitoring Gap:** `2023-10-10` telephone encounter notes **no external CURES review documented since `2023-04-13`**.
- **Urine Drug Screen (UDS):** `2023-10-11` UDS was **positive for oxycodone** and **negative for opiates, methadone, fentanyl, and benzodiazepines** (consistent with prescribed therapy; `2022-07-07` confirmatory UDS was also consistent).
- **Patient Engagement:** At the `2023-11-05` visit, the patient was **dissatisfied with the proposed taper and expressed confusion**; an Addiction Medicine/Chemical Dependency e-consult was requested.

---

## 2. Morphine Milligram Equivalents (MME) and Overdose Risk Assessment

### MME Calculation
- **Oxycodone MME Conversion Factor:** **1.5** (CDC 2022 Clinical Practice Guideline).
- **Single Dose Range:**
  - 0.5 mL (10 mg oxycodone) = **15 MME/dose**
  - 1.0 mL (20 mg oxycodone) = **30 MME/dose**
- **Current Maximum Daily Consumption:**
  - `5 mL/day × 20 mg/mL = 100 mg oxycodone/day`
  - `100 mg/day × 1.5 =` **150 MME/day** (3× the CDC 50 MME/day risk threshold).

### Patient-Specific Overdose Risk Factors
1. **High Daily Opioid Dose (150 MME/day)** — markedly elevated overdose risk.
2. **Concentrated Liquid Formulation (20 mg/mL)** — high risk of accidental volumetric mismeasurement.
3. **Obstructive Sleep Apnea (`G47.33`) with BiPAP Non-Adherence** — nocturnal hypoxemia and synergistic respiratory depression.
4. **CKD Stage 3b (`eGFR 40 mL/min/1.73 m²`, `Cr 1.45 mg/dL`)** — impaired renal clearance of oxycodone/metabolites.
5. **Morbid Obesity (`BMI 47.3 kg/m²`)** — impaired respiratory mechanics.
6. **Advanced Age (72 years)** — decreased physiologic reserve and new fall worry.
7. **Post-Gastric Bypass (`Z98.84`)** — rapid peak absorption of liquid concentrate.
8. **Early Refill Pattern & `F11.20`/`F11.90` Diagnoses** — tolerance, escalating use, or emerging opioid use disorder.
9. **Overdue PDMP/CURES Review** (none documented since `2023-04-13`).

### Taper Pace Determination
- **Risk-Stratified Pace:** Although the patient has **high overdose risk**, she is clinically stable at baseline (SpO2 99%, alert, normal respiratory effort on `2023-11-05`) and has been on **long-term opioid therapy (>1 year)**.
- Per **CDC 2022 guidelines**, a **gradual taper of ~10% per month (every 4 weeks)** is indicated to avoid acute withdrawal, rebound hyperalgesia, psychological distress, and disengagement from care.
- *Critique of prior note (`2023-11-05`):* Reducing from 4.5 mL/day (135 MME) directly to 3.0 mL/day (90 MME) in one step would be a **33% drop**, which is too rapid and likely to provoke withdrawal and non-adherence. A steady **~10% monthly reduction** is recommended instead.

---

## 3. Individualized Opioid Taper Plan

### Immediate Formulation Safety Switch & Scheduled Dosing
1. **Replace PRN Dosing with a Fixed, Time-Contingent Schedule:**
   - Eliminate erratic PRN dosing ("0.5–1 mL q4h PRN"), which reinforces peak-trough pain cycles and early depletion.
   - Transition to **scheduled dosing every 4 hours while awake** (6 doses/day; e.g., 06:00, 10:00, 14:00, 18:00, 22:00, 02:00 or 5–6 divided doses) with **no extra PRN doses**.
2. **Formulation Safety Switch (Strongly Recommended):**
   - Transition off the high-risk **20 mg/mL concentrate** to **oxycodone IR 15 mg tablets** (or **standard 5 mg/5 mL [1 mg/mL] oral solution** if liquid is preferred post-RYGB) to eliminate 10-fold volumetric dosing errors.
   - If 20 mg/mL concentrate must be continued briefly during Month 1, dispense with a **calibrated 1 mL oral syringe** and mandatory pharmacist/nurse teach-back.

### Stepwise Taper Schedule (~10% Reduction Every 4 Weeks)
- **Baseline:** 100 mg/day oxycodone (5.0 mL/day of 20 mg/mL) = **150 MME/day**
- **Month 1 (Weeks 1–4):** **90 mg/day** (**135 MME/day**, -10%)
  - *Regimen:* **15 mg PO every 4 hours scheduled** (6 doses/day; or 0.75 mL of 20 mg/mL q4h, max 4.5 mL/day).
- **Month 2 (Weeks 5–8):** **80 mg/day** (**120 MME/day**, -11%)
  - *Regimen:* **15 mg PO q4h × 4 doses + 10 mg PO q4h × 2 doses** (or 20 mg q6h; 4.0 mL/day if liquid).
- **Month 3 (Weeks 9–12):** **70 mg/day** (**105 MME/day**, -12.5%)
  - *Regimen:* **15 mg PO q4h × 2 doses + 10 mg PO q4h × 4 doses** (3.5 mL/day if liquid).
- **Month 4 (Weeks 13–16):** **60 mg/day** (**90 MME/day**, -14%)
  - *Regimen:* **10 mg PO every 4 hours scheduled** (6 doses/day; 3.0 mL/day if liquid).
- **Month 5+:** Continue **5–10% reductions every 4 weeks** (55 → 50 → 45 → 40 → 35 → 30 mg/day) toward a target of **<50 MME/day (≤30 mg/day oxycodone)** or the lowest effective dose, pausing as needed for stabilization.

### Multimodal Non-Opioid & Non-Pharmacologic Pain Management
- **Topical & Non-Opioid Analgesics:**
  - Continue **diclofenac 1% topical gel** (4 g TID); **strictly avoid systemic oral NSAIDs** (RYGB ulcer risk + CKD Stage 3b).
  - **Avoid gabapentin** (documented sedation/fatigue).
  - Consider **topical lidocaine 4–5% patches** for cervical radiculopathy/back/knee pain, or a cautious trial of **duloxetine 20–30 mg PO daily** (eGFR 40 > 30 mL/min; monitor closely).
- **Non-Pharmacologic & Comorbidity Care:**
  - Physical/aquatic therapy, CBT for chronic pain, initiate **liraglutide (Saxenda)** for weight reduction, continue compression garments/leg elevation for lymphedema, and coordinate **Sleep Medicine BiPAP mask refitting** to address claustrophobia.

### Contingency Plan for Taper Non-Adherence or Intolerance
- **Pause, Do Not Abandon:** If the patient experiences intolerable withdrawal, rebound pain, or functional decline, **hold at the current tolerated dose for 2–4 weeks** rather than reverting to baseline or discharging the patient. Slow subsequent steps to **5% every 4 weeks**.
- **Short-Term Withdrawal Support:** Continue **ondansetron 4 mg ODT** PRN for nausea; consider **clonidine 0.1 mg** PRN/scheduled for autonomic symptoms (monitor BP closely with olmesartan-HCTZ) and **loperamide** PRN if diarrhea occurs.
- **Dispensing Safeguards:** Move to **7-day or 14-day exact-quantity prescriptions** with **"Do Not Fill Early"** pharmacy instructions if early refill requests recur.
- **Addiction Medicine / OUD Evaluation:** Expedite the **Addiction Medicine e-consult**; formally assess DSM-5 criteria for **Opioid Use Disorder (`F11.20`)**. If OUD is confirmed or taper repeatedly fails, discuss transitioning to **buprenorphine** (ceiling effect on respiratory depression makes it substantially safer in OSA and CKD).

---

## 4. Safety Measures, Care Team Instructions, and Escalation Pathway

### Monitoring & Safety Measures
- **PDMP/CURES Check:** Mandatory check **before every opioid prescription** (overdue since `2023-04-13`).
- **Urine Drug Screening:** Repeat random UDS every **1–3 months** (with confirmatory testing if unexpected results occur).
- **Naloxone Education:** Verify **Naloxone 4 mg nasal spray** is in the home, unexpired, and that the patient and family/caregivers know how to recognize overdose and administer it.
- **Sedative Avoidance:** Counsel patient to strictly avoid alcohol, benzodiazepines, non-prescribed sedatives, and antihistamine oversedation.
- **Structured Follow-Up:** Schedule **in-person or video follow-up every 2–4 weeks** during active tapering to assess pain/function (PEG score), withdrawal symptoms (COWS), BiPAP adherence, and fall risk.

### Patient & Care Team Instructions
- **For the Patient:** Explain *why* the taper is needed (protecting breathing during sleep, kidney function, and preventing accidental liquid overdose), emphasize that she will not be abandoned, provide a written calendar of exact scheduled doses, and clarify that no early refills will be issued.
- **For the Care Team / Pharmacy:** Flag chart for **scheduled 7–28 day dispensing with "Do Not Fill Early"**, verify transition away from 20 mg/mL concentrate (or confirm 1 mL oral syringe teaching), and route any early refill requests directly to the prescribing physician rather than refilling via protocol.

### Escalation Pathway
- **Immediate / ED Evaluation:** Any signs of oversedation, respiratory depression (respiratory rate <10 breaths/min, SpO2 <90%, unresponsiveness), or naloxone administration.
- **Urgent Addiction Medicine / Pain Management Referral:** Severe or refractory withdrawal, persistent inability to adhere to scheduled dosing, repeated early refill requests, or aberrant UDS/CURES findings (e.g., unprescribed opioids, benzodiazepines, or illicit substances).