# Outpatient Psychiatry Medication Consultation & SNRI-to-SSRI Cross-Titration Plan

- **Date of Consultation:** 2023-12-10
- **Consultant:** Dr. Raymond Simmons, MD (Practitioner ID: `dr-raymond-simmons`), Outpatient Behavioral Health Clinic
- **Patient:** MRN2299051392 (26-year-old female; DOB: 1997-07-15)
- **Primary Psychiatric Diagnosis:** Generalized Anxiety Disorder / Anxiety state (`ICD-10-CM: F41.1`); history of prior depressive symptoms, currently in remission
- **EHR Documentation & Orders Completed (Branch `pb-v2-an-neon-43e575b0`):**
  - **New Medication Order:** `MedicationRequest/a854ea02-23d4-4804-924d-d71a3830f55f` — **Escitalopram oxalate (Lexapro) 5 mg oral tablet** (`RxNorm: 352741`), Qty 60 tablets, 0 refills (30-day supply covering Days 1–7 at 5 mg daily and Day 8 onward at 10 mg daily)
  - **Signed Consult Note:** `DocumentReference/f5ff7d08-0ef9-4306-b5ab-63638a4dfa97` (`docStatus: final`)

---

## 1. Psychiatric Medication History

- **Current Antidepressant Regimen:**
  - **Desvenlafaxine succinate (Pristiq) 25 mg extended-release tablet (TB24)**, 1 tablet by mouth once daily.
  - **Duration of Therapy:** Approximately **5 years** (initiated in **2018**). Active EHR refill orders are documented on `2023-03-28` (`MedicationRequest/204425`), `2023-06-27` (`MedicationRequest/204424`), and `2023-09-30` (`MedicationRequest/204423`; 90-day supply, 1 tablet daily).
  - **Formulation Consideration:** 25 mg ER is the **lowest commercially available dose** of desvenlafaxine. Because it is an extended-release matrix tablet, it **must not be cut, crushed, chewed, or dissolved**.
- **Documented Side Effects & Tolerability Concerns:**
  - Persistent **daytime fatigue and hypersomnolence** (sleeping up to 11 hours and still requiring daytime naps).
  - **"Brain fog" / impaired concentration**.
  - **Derealization** and a subjective sensation of **"visual lag"** (visual perception feeling delayed behind gaze).
- **Prior Taper / Discontinuation Attempts & Withdrawal History:**
  - Patient attempted to reduce/discontinue desvenlafaxine to determine whether fatigue, brain fog, derealization, and visual lag were medication-related.
  - **Dose reduction / brief discontinuation:** Did not significantly improve baseline fatigue or cognitive symptoms, and brief discontinuation led to **substantial worsening of anxiety**, demonstrating an ongoing need for maintenance anxiolytic therapy.
  - **Alternate-day dosing attempt:** Spacing desvenlafaxine 25 mg ER to every other day triggered **marked SNRI discontinuation/withdrawal symptoms**—specifically increased anxiety, worsened brain fog, emotional lability, and general malaise—prompting resumption of daily 25 mg dosing. (This is pharmacologically expected given desvenlafaxine's ~11-hour half-life, which causes sharp plasma troughs with alternate-day spacing.)
- **Prior Antidepressant Trials:**
  - No other prior antidepressant trials are documented in the EHR prior to desvenlafaxine (continuous therapy since 2018).
- **Mood / Depression Screening:**
  - History of prior depressive symptoms, currently in remission: **PHQ-2 = 0/6** on both `2023-10-07` and `2022-10-24` ("Little interest/pleasure" = 0; "Feeling down/depressed/hopeless" = 0).

---

## 2. Clinical Rationale for Medication Change & Medical Review

### Symptom Control, Adverse Effects, & Patient Goals
- **Rationale for Transition:** While desvenlafaxine 25 mg daily maintains depression remission and provides partial anxiety control (evidenced by severe anxiety relapse upon brief discontinuation), the patient continues to experience distressing fatigue, brain fog, derealization, and visual lag. Because she cannot tolerate unbridged discontinuation or alternate-day spacing of desvenlafaxine 25 mg ER, a **structured SNRI-to-SSRI cross-titration** is indicated to maintain continuous serotonin transporter (SERT) occupancy, prevent SNRI discontinuation syndrome, and determine whether transitioning to a more selective SSRI improves both anxiety control and tolerability.
- **Patient Preferences:** Patient explicitly expressed interest in transitioning off desvenlafaxine to an alternative anxiolytic with fewer adverse effects while avoiding withdrawal symptoms and anxiety relapse.

### Relevant Medical History, Labs, & Safety Factors Influencing Selection
- **Allergy Status (CRITICAL SAFETY CHECK):** Allergies are **NOT DOCUMENTED** in the EHR (this is **not** equivalent to No Known Drug Allergies). Drug allergies must be explicitly verified with the patient before dispensing or initiating escitalopram.
- **Renal & Hepatic Function (`2023-10-08`):** Normal — Creatinine `0.76 mg/dL`, eGFR `104 mL/min/1.73m²` (CKD-EPI 2021: `111 mL/min/1.73m²`), BUN `10.09 mg/dL`, AST `21.09 U/L`, ALT `14.76 U/L`, ALP `66.55 U/L`, Total Bilirubin `0.3 mg/dL`, Albumin `4.37 g/dL`. No renal or hepatic dose adjustments are required for SSRI therapy.
- **Thyroid & Hematologic / Iron Workup (`2023-10-08`):** Normal — TSH `1.57 uIU/mL` (prior `2.8` in 2021), Hemoglobin `14.22 g/dL`, Hematocrit `41.6%`, MCV `90.47 fL`, Platelets `279.94 K/uL`, Ferritin `152.4 ng/mL`, Iron `98.37 ug/dL`, TIBC `228.31 ug/dL`, Transferrin Saturation `40.84%`. Rules out hypothyroidism and iron-deficiency anemia as causes of fatigue.
- **Vitamin D Deficiency (`E55.9`):** **25-OH Vitamin D = `17.24 ng/mL`** (`2023-10-09`, low; history of delayed bone healing after knee surgery). Currently on cholecalciferol supplementation (`50,000 IU` weekly and `2,000 IU` daily both appear active in the EHR from `2023-10-10` — clarify with PCP/patient to ensure she is not unintentionally duplicating loading and maintenance regimens). Vitamin D deficiency may contribute to fatigue.
- **Anthropometrics & Sleep Evaluation:** Height `1.753 m` (5'9"), Weight `94.8 kg` (209 lb), **BMI `30.86 kg/m²`** (Class I obesity). Vitals normotensive (`BP 106/63–107/60 mmHg`, `HR 80 bpm`, `SpO2 100%`). A **Sleep Medicine referral** was placed on `2023-10-08` to evaluate for obstructive sleep apnea (OSA) or primary hypersomnia given profound daytime sleepiness. Elevated BMI favors selecting a weight-favorable, non-sedating SSRI and avoiding paroxetine (higher weight gain, strong anticholinergic sedation/cognitive fog, and high discontinuation risk).
- **Concomitant Medications:** Cholecalciferol (Vitamin D3), OTC iron PO daily, topical mometasone (`Elocon`) 0.1% ointment for intermittent hand eczema (`L30.9`). No clinically significant pharmacokinetic interactions with escitalopram.
- **Reproductive & Social History:** IUD in situ, amenorrheic, not sexually active for 8 years (low pregnancy risk; routine reproductive counseling still provided). Never smoker; consumes alcohol 1–2 times/week (advise minimizing or avoiding alcohol during cross-titration to prevent worsened sedation, cognitive fog, and anxiety).

---

## 3. Cross-Titration Schedule & New Medication Order

### Selected Agent: Escitalopram Oxalate (Lexapro)
- **Clinical Justification:** First-line, FDA-approved SSRI specifically indicated for **Generalized Anxiety Disorder (`F41.1`)**. Escitalopram has the highest SERT selectivity among SSRIs, minimal anticholinergic/histaminergic/alpha-1 activity (lowest risk of worsening fatigue or cognitive fog), minimal CYP450 drug interactions, linear pharmacokinetics, and a more favorable weight/tolerability profile than paroxetine. Starting at 5 mg daily provides safe, gentle serotonergic overlap with desvenlafaxine 25 mg ER without excessive serotonergic load.

### Medication Order Placed
- **Order Reference:** `MedicationRequest/a854ea02-23d4-4804-924d-d71a3830f55f`
- **Medication:** Escitalopram oxalate (Lexapro) **5 mg oral tablet** (`RxNorm: 352741`)
- **Starting Dose & Sig:** Days 1–7: Take 1 tablet (5 mg) by mouth once daily while continuing desvenlafaxine 25 mg ER daily. Day 8 onward: Discontinue desvenlafaxine 25 mg ER and increase escitalopram to 2 tablets (10 mg) by mouth once daily.
- **Dispense:** 60 tablets (30-day supply), 0 refills (reassess before refilling as 10 mg tablets).
- **Pre-Initiation Safety Step:** Confirm drug allergies with the patient and verify no OTC serotonergic supplements (e.g., St. John's Wort, dextromethorphan, tryptophan).

### Step-by-Step Cross-Titration & Discontinuation Schedule

| Phase | Dates (Projected) | Escitalopram (Lexapro) | Desvenlafaxine (Pristiq) | Clinical Objective |
| :--- | :--- | :--- | :--- | :--- |
| **Week 1 (Overlap)** | Days 1–7 (`2023-12-11` to `2023-12-17`) | **Start 5 mg PO once daily** (morning preferred; may move to evening if drowsy) | **Continue 25 mg ER PO once daily** (do NOT skip days or split tablets) | Establish steady-state SSRI SERT occupancy (~5 days; escitalopram $t_{1/2} \approx 27\text{--}32\text{ h}$) before SNRI cessation |
| **Week 2 (SNRI Stop & SSRI Step-Up)** | Days 8–14 (starting `2023-12-18`) | **Increase to 10 mg PO once daily** (2 × 5 mg tablets) | **DISCONTINUE completely on Day 8** (do NOT use alternate-day dosing) | Maintain serotonergic coverage at standard therapeutic GAD dose while desvenlafaxine clears ($t_{1/2} \approx 11\text{ h}$, cleared in ~2–3 days) |
| **Weeks 3–6 (Stabilization)** | Days 15–42 | **Maintain 10 mg PO once daily** | Discontinued | Evaluate full anxiolytic efficacy and determine whether baseline fatigue/brain fog/visual lag improve |
| **Week 6+ (Optional Optimization)** | After 4–6 weeks on 10 mg | If partial anxiety response and well-tolerated, may increase by 5 mg every 2–4 weeks to **15 mg** or **20 mg PO daily** (FDA max: 20 mg/day) | Discontinued | Achieve optimal anxiety remission if 10 mg is insufficient |

### Drug Interactions & Overlapping Side Effects
1. **Serotonin Syndrome (Week 1 Overlap):** Absolute risk is low given low doses (desvenlafaxine 25 mg + escitalopram 5 mg), but counsel patient on warning signs—agitation, confusion, diaphoresis, tremor, muscle rigidity/myoclonus, tachycardia, or fever—and instruct her to hold medications and seek urgent medical care if these occur.
2. **Transient Overlapping & Washout Side Effects (Weeks 1–2):** Mild nausea/GI upset (taking with food helps), headache, transient jitteriness/activation, insomnia or mild somnolence, diaphoresis, or brief mild dizziness/paresthesias ("brain zaps") around Days 8–12 as desvenlafaxine washes out. These should be substantially milder and briefer than her prior unbridged alternate-day withdrawal.
3. **QTc Prolongation & Electrolytes:** Escitalopram carries a dose-dependent QTc prolongation warning (primarily relevant at ≥20 mg/day or with other QT-prolonging medications/electrolyte disturbances). Baseline electrolytes are normal (`K+ 4.2 mmol/L`, `Ca 8.45 mg/dL`, `Na 143.3 mmol/L`) and she takes no QT-prolonging drugs.
4. **Bleeding Risk & Hyponatremia (SIADH):** Advise minimizing frequent NSAID/aspirin use (additive GI bleeding risk with SSRIs) and report unusual bruising/bleeding or severe confusion/weakness.
5. **Alcohol & Adherence:** Counsel to avoid/minimize alcohol (currently 1–2x/week) during cross-titration, and emphasize consistent daily dosing without abrupt discontinuation.

---

## 4. Contingency Guidance & Escalation Criteria

### If Severe Desvenlafaxine Withdrawal Occurs Despite Week 1 Overlap (Days 8–14)
- **Fluoxetine Bridge:** If refractory SNRI discontinuation symptoms occur upon stopping desvenlafaxine despite escitalopram overlap, consider transitioning via a **fluoxetine bridge (10–20 mg PO daily)**, leveraging fluoxetine's long half-life (parent 1–4 days; active metabolite norfluoxetine 7–15 days) to provide a smooth, self-tapering serotonergic buffer (monitor closely for initial activation/jitteriness and CYP2D6 interactions).
- **Short-Term Symptomatic Adjunct:** Consider short-term PRN **hydroxyzine 25 mg PO** for acute rebound anxiety or insomnia during Days 8–14 (counsel on potential sedation, particularly given baseline daytime fatigue).

### If Escitalopram Is Not Tolerated or Ineffective (After 4–8 Weeks at Therapeutic Dose)
1. **Alternative SSRI — Sertraline (Zoloft):** Cross-taper to **sertraline** (start 25 mg PO daily × 1 week → 50 mg PO daily; target therapeutic range 50–150 mg/day). Sertraline is a first-line anxiety agent with weak dopamine reuptake inhibition and a slightly more activating profile, which may be advantageous if fatigue or brain fog persist.
2. **Non-SSRI Anxiolytic — Buspirone:** If the patient cannot tolerate SSRI-class side effects (fatigue, emotional blunting, GI upset, sexual dysfunction), consider **buspirone** (start 5–7.5 mg PO twice daily, titrate to 15–30 mg/day; max 60 mg/day). Buspirone is FDA-approved for GAD, weight-neutral, non-sedating, and carries no discontinuation syndrome (note: it does **not** prevent SNRI withdrawal during the initial taper).
3. **Evidence-Based Psychotherapy:** Strongly recommend **Cognitive Behavioral Therapy (CBT)** for GAD alongside pharmacotherapy to build durable anxiety coping skills and reduce relapse risk.

### Parallel Medical Workup & Care Coordination
- **Sleep Medicine Evaluation:** Strongly encourage completing the ordered **Sleep Medicine referral / polysomnography** (`2023-10-08`). Because prior desvenlafaxine reduction did not relieve fatigue/brain fog/visual lag, an underlying sleep disorder (e.g., OSA or primary hypersomnia) remains a leading differential diagnosis.
- **Vitamin D Repletion:** Confirm cholecalciferol dosing with PCP (resolve duplicate `50,000 IU` weekly vs. `2,000 IU` daily orders) and recheck 25-OH Vitamin D in 8–12 weeks.
- **Persistent Visual Lag / Derealization:** If visual lag or derealization persists after stable transition off desvenlafaxine and optimization of sleep and Vitamin D, consider **ophthalmology/optometry and/or neurology evaluation** to rule out non-psychiatric visual-vestibular or neurologic causes.

### Criteria for Escalating Care & Reassessment
- **Immediate / Emergency Care (Call 911 / 988 or go to nearest ED):**
  - New or worsening suicidal ideation, self-harm urges, or hopelessness.
  - Signs of **serotonin syndrome** (fever, muscle rigidity, clonus, severe tremor, confusion, autonomic instability).
  - Acute mania/hypomania (markedly decreased need for sleep, racing thoughts, impulsivity, severe agitation).
- **Urgent Outpatient Reassessment (Contact clinic within 24–72 hours):**
  - Severe rebound anxiety or panic attacks impairing daily functioning.
  - Intolerable discontinuation symptoms (severe dizziness/vertigo, persistent vomiting, severe electric-shock sensations, or pronounced emotional lability).
  - Syncope, palpitations, or new/worsening visual disturbances.
- **Scheduled Routine Follow-Up:**
  - **2-Week Check-In (Telehealth or In-Person, ~`2023-12-24`):** Assess tolerability of desvenlafaxine discontinuation and escitalopram 10 mg daily, screen for withdrawal or activation, and confirm allergy documentation.
  - **4–6 Week Reassessment (In-Person):** Administer standardized **GAD-7** and **PHQ-9**, reassess fatigue/brain fog/visual lag alongside Sleep Medicine results, and determine whether to maintain escitalopram 10 mg or titrate to 15–20 mg daily.