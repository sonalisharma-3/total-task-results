# Methadone Taper Guidance & Clinical Assessment Plan

**Date/Time:** 2022-11-29T22:13:00+00:00  
**Provider:** Dr. Julia Ortiz (`dr-julia-ortiz`), Outpatient Family Medicine  
**Patient:** `MRN5556203098` (70-year-old female; DOB: 1952-03-20; Weight: 56.7 kg [125 lb] on 2022-11-19; Height: 1.58 m [5'2.21"])  
**EHR Documentation:** Signed Progress Note `DocumentReference/20720c6b-67db-4fd9-a16a-f4febdd47b8e` on branch `pb-an-hydrogen-ecee036d`

---

## 1. Clinical History & Risk Assessment

### Current Opioid Regimen & Duration of Therapy
- **Active Prescription:** `methadone (Dolophine) 5 mg tablet`, prescribed as `1 tablet (5 mg) PO Q12H PRN` (60 tablets, 0 refills; most recent `MedicationRequest/52323` on 2022-11-05).
- **Actual Patient Intake:** Per the 2022-11-19 Progress Note (`DocumentReference/53046`), the patient takes **methadone 5 mg once daily** (1 tablet daily).
- **Duration of Therapy:** **>8 years** of continuous methadone therapy (45 prescriptions on record from `2014-09-27` through `2022-11-05`), initially prescribed 5 mg Q8H PRN (2014–2019) and Q12H PRN since 12/2019.
- **Indication & Agreements:** Chronic cervical pain (`M54.2, G89.29`) and thoracic outlet syndrome (`G54.0`), with documented Opioid/Methadone Dependence (`F11.20`) and a signed Controlled Substance Agreement (`Z79.899`).
- **Prior Taper Context:** A 2019 trial of liquid methadone (`5 mg/5 mL`, 4 mg daily) was discontinued because traveling with large liquid volumes to visit grandchildren was impractical. The patient now expresses readiness to discontinue opioids completely, motivated in part by recent pharmacy supply constraints.

### Relevant Comorbidities Affecting the Taper Plan
- **Chronic Pain Syndromes:** Thoracic outlet syndrome (`G54.0`), chronic neck pain/cervicalgia (`M54.2, G89.29`), degenerative disc disease (`IMO0002`), chronic bilateral low back pain without sciatica (`M54.50, G89.29`), and left medial knee pain (`M25.562`). High risk of pain flares and rebound hyperalgesia during dose reductions.
- **Neurologic & Fall Risk (CRITICAL):** Frequent falls (`R29.6` — STEADI screening on 2022-11-19 documents **4 falls in the past year, including a fall with injury**), balance problems (`R26.89`), vertigo (`R42`, occasional pre-vertigo sensations), and osteopenia (`M85.80`). Sedating or hypotensive adjuncts pose a major risk of injurious falls and fractures.
- **Psychiatric & Sleep History:**
  - Recurrent major depressive disorder, in full remission (`F33.42`); PHQ-9 on 2022-11-18 was **1** (minimal; mild sleep disturbance).
  - Generalized anxiety disorder (`F41.1`); GAD-7 on 2022-11-18 was **0** (minimal, down from 6 in 07/2022).
  - Primary insomnia (`G47.00`).
  - Currently taking **duloxetine 20 mg PO daily** (`MedicationRequest/52328`), which is sub-therapeutic for chronic pain, GAD, and MDD.
- **Endocrine, Renal & Hepatic Function:**
  - Hypothyroidism (`E03.9`), well-controlled on levothyroxine 75 mcg PO daily (`TSH 1.65 uIU/mL` on 2022-10-09).
  - Mildly reduced renal function: Creatinine `1.01–1.05 mg/dL`, BUN `22–22.8 mg/dL`, eGFR (CKD-EPI 2021) `57–60 mL/min/1.73m²` (`2022-10-09`); Potassium `5.0–5.07 mmol/L`.
  - Normal hepatic function: AST `18 IU/L`, ALT `17 IU/L`, Total Bilirubin `0.5 mg/dL`, Alk Phos `103 IU/L` (`2022-10-09`).
- **Post-Acute Sequelae of COVID-19 (PASC, `U09.9`):** Improving stamina/energy; working full-time.

### Vital Signs & Adjunct Medication Safety
- **Blood Pressure Trend:** Consistently **low-normal to borderline hypotensive**:
  - `2022-11-19`: **98/56 mmHg** (note) / **99/53 mmHg** (`Observation/52806`), HR 67 bpm, Temp 97.04°F (37.1°C).
  - `2022-07-02`: **101/59 mmHg** / **103/59 mmHg**.
  - Historical range (2014–2022): SBP 94–122 mmHg, DBP 44–72 mmHg.
- **Critical Safety Implication:** **Alpha-2 adrenergic agonists (clonidine, lofexidine, tizanidine) are CONTRAINDICATED / UNSAFE** in this patient. With baseline BP ~98–99/53–56 mmHg, HR 67 bpm, vertigo, and 4 falls in the past year, alpha-2 agonists carry an unacceptably high risk of symptomatic hypotension, bradycardia, orthostasis, syncope, and injurious falls.

### Allergies & Medication Reconciliation Alerts
- **Undocumented in Structured Allergies, Documented in Clinical Note (`DocumentReference/53051`, 2022-10-08):**
  - **NSAIDs** (adverse reaction), **Piroxicam / Piroxicam betadex** (hives/urticaria), **Rofecoxib** (hives, abdominal pain), and **Sulfonamide antibiotics** (hives, vomiting).
  - **ALL NSAIDs (oral and topical) are CONTRAINDICATED.**
- **Stale Active Orders Requiring Reconciliation:**
  - **`naltrexone 50 mg PO daily`** (`MedicationRequest/52334`, ordered 2022-02-27): **CRITICAL** — naltrexone is an opioid antagonist and must NOT be taken concurrently with methadone (would precipitate severe acute opioid withdrawal). Confirm patient is not taking it and discontinue the active order.
  - **`aripiprazole 4 mg PO daily`** (`MedicationRequest/52330`, ordered 2022-06-26): Progress notes indicate she never initiated this; clarify and discontinue to avoid unintended sedation/orthostasis.

---

## 2. Methadone Taper Protocol

### Pharmacokinetic & Dosing Rationale
- Because the patient has been on methadone for **>8 years**, guidelines recommend an **ultra-gradual taper** (~10% per step, slowing further below 5 mg/day where fixed-mg reductions represent larger percentage drops).
- Methadone has a long, variable half-life (~24–36 hours) and requires **5–7 days to reach steady state** after any dose change. Each step should be held for **2–4 weeks** (ideally 4 weeks) before advancing, and only if withdrawal and pain are tolerable.
- **Dosing Frequency:** Maintain **once-daily dosing** (matching her current 5 mg once-daily intake) rather than splitting doses, which preserves steady-state trough levels and simplifies adherence.
- **Formulation:** Use **methadone 5 mg scored tablets** with a pill cutter (quartering/halving tablets and using alternate-day dosing), avoiding the travel burden of large-volume liquid methadone.

### Stepwise Taper Schedule (Starting from 5 mg/day)
| Step | Timeline | Average Daily Dose | Tablet Regimen (5 mg Scored Tablets) | % Reduction from Prior Step |
| :--- | :--- | :--- | :--- | :--- |
| **Step 1** | Weeks 1–4 | **~4.375 mg/day** | Alternate **5 mg (1 tab)** and **3.75 mg (3/4 tab)** every other day | −12.5% |
| **Step 2** | Weeks 5–8 | **3.75 mg/day** | **3.75 mg (3/4 tab)** once daily | −14.3% |
| **Step 3** | Weeks 9–12 | **~3.125 mg/day** | Alternate **3.75 mg (3/4 tab)** and **2.5 mg (1/2 tab)** every other day | −16.7% |
| **Step 4** | Weeks 13–16 | **2.5 mg/day** | **2.5 mg (1/2 tab)** once daily | −20.0% |
| **Step 5** | Weeks 17–20 | **~1.875 mg/day** | Alternate **2.5 mg (1/2 tab)** and **1.25 mg (1/4 tab)** every other day | −25.0% |
| **Step 6** | Weeks 21–24 | **1.25 mg/day** | **1.25 mg (1/4 tab)** once daily | −33.3% |
| **Step 7** | Weeks 25–28 | **~0.625 mg/day** | **1.25 mg (1/4 tab)** every other day (or Mon/Wed/Fri) | −50.0% |
| **Step 8** | Week 29+ | **0 mg/day** | **Discontinue completely** if Step 7 tolerated for 2–4 weeks | Complete cessation |

- **Precision Alternative (<2.5 mg/day):** If quartering tablets is difficult or inaccurate, prescribe a small, travel-friendly bottle (e.g., 30–60 mL) of **methadone 5 mg/5 mL (1 mg/mL) oral solution** with an oral syringe for sub-2.5 mg/day dosing (1–2 mL/day).
- **Monitoring & Safety:**
  - Verify baseline **ECG/QTc** (confirm QTc <450–470 ms; QTc risk decreases as methadone is tapered).
  - Perform updated **PDMP (CURES)** check (last documented 2018) and baseline **Urine Drug Screen (UDS)**.
  - Follow up every **2–4 weeks** to assess **COWS** (Clinical Opiate Withdrawal Scale), pain, mood/anxiety (PHQ-9/GAD-7), sleep, and **orthostatic blood pressure**.
  - Ensure **naloxone (Narcan) rescue kit** is on hand and counsel on loss of opioid tolerance during/after tapering.

---

## 3. Adjunct Medications for Withdrawal Symptom Management

| Target Symptom | Recommended First-Line Strategy | Medications to AVOID & Rationale |
| :--- | :--- | :--- |
| **Pain** *(neck, TOS, low back, rebound hyperalgesia)* | • **Optimize Duloxetine:** Increase from 20 mg to **30 mg PO daily** for 1–2 weeks, then **60 mg PO daily** (therapeutic target for chronic musculoskeletal pain, GAD, and MDD). *Monitor for mild orthostasis/hyponatremia; note moderate CYP2D6 inhibition (minimal clinical impact as methadone is tapered down).*<br>• **Acetaminophen:** **500–650 mg PO q6h PRN** (max 2,000–3,000 mg/day; safe with normal LFTs).<br>• **Topical Analgesics:** **Lidocaine 4% OTC or 5% Rx patch** (12h on/12h off) or capsaicin.<br>• **Non-pharmacologic:** Continue PT, core stabilization, ergonomics, heat/ice. | • **ALL Oral & Topical NSAIDs** (ibuprofen, naproxen, meloxicam, celecoxib, diclofenac): **CONTRAINDICATED** due to documented NSAID/piroxicam/rofecoxib allergy (urticaria, abdominal pain). |
| **Agitation & Autonomic Withdrawal** | • **Pace/Hold the Taper:** Slowing or pausing reductions is the safest, most effective intervention.<br>• **Optimize Duloxetine** (as above). | • **Clonidine, Lofexidine, Tizanidine:** **AVOID** due to baseline BP 98–99/53–56 mmHg, HR 67, vertigo, and 4 falls/year (high risk of hypotension, syncope, fractures).<br>• **Hydroxyzine:** Generally avoid in age 70 (Beers criteria: anticholinergic/sedation/fall risk). |
| **Anxiety** | • **Duloxetine optimization** (up to 60 mg daily).<br>• **Buspirone:** **5 mg PO BID** (titrate slowly) if persistent anxiety; non-sedating, no respiratory depression or BP lowering.<br>• **Non-pharmacologic:** CBT, mindfulness, breathing techniques. | • **Benzodiazepines:** **AVOID** due to high fall/delirium risk in age 70 and synergistic CNS/respiratory depression with methadone. |
| **Insomnia** | • **CBT-I & Sleep Hygiene** (first-line).<br>• **Melatonin:** **1–3 mg PO** 30–60 min before bedtime.<br>• **Ramelteon 8 mg PO QHS** if melatonin is insufficient (non-habit-forming, no orthostasis). | • **Zolpidem / Z-drugs, Benzodiazepines:** **AVOID** (Beers criteria high fall/fracture risk).<br>• **Trazodone:** **AVOID** (orthostatic hypotension risk with BP 98/56).<br>• **Diphenhydramine / Doxylamine:** **AVOID** (anticholinergic/delirium/fall risk). |
| **GI Withdrawal** *(if needed)* | • **Ondansetron 4 mg PO q8h PRN** for nausea *(verify normal QTc first due to additive QTc risk with methadone)*.<br>• **Loperamide 2 mg PO PRN** (max 8 mg/day) for diarrhea. | • High-dose loperamide (QTc prolongation). |

---

## 4. Contingency Plan

If the primary taper is **not tolerated** (e.g., COWS ≥5–8, intolerable pain flare, severe insomnia/anxiety, or functional decline):
1. **Pause / Hold Current Dose:** Hold at the current step for an additional **2–4 weeks** rather than forcing a reduction. Reassure the patient that pausing is a normal, successful part of tapering.
2. **Step Back One Level:** Return to the last well-tolerated dose, stabilize for 2–4 weeks, and resume with smaller decrements (e.g., 5% reductions or alternate-day micro-steps).
3. **Low-Dose Liquid Precision (<2.5 mg/day):** Offer a small travel-sized bottle of methadone 1 mg/mL oral solution with an oral syringe for sub-2.5 mg micro-tapering.
4. **Transition to Buprenorphine** *(patient already expressed openness to buprenorphine in `DocumentReference/53046`)*:
   - **Criteria for Considering Buprenorphine:**
     1. Inability to tolerate methadone reductions below 2.5–5 mg/day despite holding/slowing;
     2. Persistent, distressing withdrawal symptoms or cravings;
     3. Worsening chronic pain requiring partial mu-opioid agonist analgesia;
     4. Functional decline or relapse risk.
   - **Transition Protocol:** Coordinate with **Chemical Dependency / Addiction Medicine** (e-consult already placed). Because methadone has a long half-life, use either:
     - **Low-dose (Bernese method) microdosing cross-taper** (initiating sublingual/buccal buprenorphine 0.5 mg and titrating up over ~7 days while continuing methadone 5 mg, then stopping methadone) to avoid precipitated withdrawal; **OR**
     - **Standard induction** after waiting 48–72+ hours until moderate withdrawal (COWS ≥11–13).
5. **Shared Decision-Making / Harm Reduction:** If complete opioid discontinuation proves unsafe or causes unacceptable functional impairment despite all strategies, re-evaluate goals collaboratively and consider maintaining the lowest effective, stable dose (e.g., 1.25–2.5 mg/day) rather than risking unsafe self-management.