# Psychiatry Consultation & Antidepressant Augmentation Recommendation

**Date/Time:** 2023-03-15 07:00-07:00  
**Patient:** Patient MRN5398432401 (64-year-old female; DOB: 1958-10-24)  
**Consulting Service:** Outpatient Academic Psychiatry  
**Consultant:** Kyle Tucker, MD (Practitioner ID: `dr-kyle-tucker`)  
**Referring Clinician:** Primary Care Physician  
**Reason for Consultation:** Worsening depressive symptoms despite ongoing venlafaxine ER therapy; psychiatric history review, evaluation of treatment resistance, pharmacologic augmentation strategy, and multidisciplinary care recommendations.  
**EHR Actions Completed:** Comprehensive chart, medication ledger, laboratory, vital sign, and specialty note review completed; formal **Psychiatry Consult Note (LOINC `11488-4`)** documented and saved in the patient's EHR (`DocumentReference/a1850705-a945-4b26-8451-21e44310b8bb`).

---

## 1. Review of Psychiatric History, Prior Trials, and Comorbidities

### A. Psychiatric Diagnoses & Longitudinal Symptom Trajectory
* **Primary Psychiatric Diagnoses:**
  * **Major Depressive Disorder (MDD), severe without psychotic features / recurrent-chronic course** (`F32.2`, `F32.A`), currently meeting criteria for **Treatment-Resistant Depression (TRD)** / partial non-remission with acute worsening.
  * **Comorbid Generalized / Unspecified Anxiety Disorder** (`F41.1`, `F41.9`).
  * **Complex Sleep-Wake Disorders:** Moderate obstructive sleep apnea (`G47.33`; 2013 in-lab PSG AHI 15.6, supine AHI 25, PLMI 20.2; 02/2022 home sleep test pAHI 1.6; repeat overnight in-lab PSG re-ordered 02/21/2023), nightmare disorder (`F51.5`), psychophysiologic insomnia (`F51.04`), circadian rhythm sleep disorder—irregular sleep-wake type (`G47.23`), and severe hypersomnolence (`R40.0`) characterized by episodes of sleeping up to 24 hours alternating with 48-hour sleepless stretches, sleep vocalizations, and extreme difficulty awakening (e.g., 94 missed family phone calls).
  * **Nicotine Dependence** (`F17.200`): Active daily cigarette smoker (~1 pack/day, 45 pack-years). Denies alcohol or illicit drug use.
* **Serial PHQ-9 Trajectory:**
  * **02/17/2022 — Total Score: 22 (Severe):** Near-daily anhedonia (3), depressed mood (3), sleep disturbance (3), fatigue/anergia (3), appetite disturbance (3), guilt/failure (3); concentration (2); psychomotor change (1); **Item 9 (thoughts of death/self-harm) = 1 (several days)**. Functional impact: *"Extremely difficult."*
  * **06/27/2022 — Total Score: 20 (Severe):** Persistent near-daily anhedonia (3), sleep disturbance (3), fatigue (3), appetite changes (3); depressed mood (2), guilt (2), concentration (2), psychomotor changes (2); Item 9 = 0. Functional impact: *"Extremely difficult."*
  * **11/01/2022 — Total Score: 16 (Moderately Severe):** Partial reduction but persistent core symptoms—anhedonia (2), depressed mood (2), **near-daily sleep disturbance (3/3)**, **near-daily low energy/fatigue (3/3)**, poor concentration (2), psychomotor slowing/restlessness (2); Item 9 = 0. Functional impact remained *"Extremely difficult."*
  * **Late Dec 2022 – March 2023:** Engaged in psychotherapy with brief subjective improvement noted on 12/28/2022, followed by worsening depressive symptoms in early 2023 amid severe homebound isolation (*"rarely leaves the home"*), escalating craniofacial/musculoskeletal pain, sleep-wake collapse, and specialty care distress.

### B. Current and Past Psychiatric Medications & Tolerability
1. **Venlafaxine XR (Effexor XR) 225 mg PO daily** *(active orders combining 150 mg + 75 mg extended-release capsules from at least 03/16/2022 through 03/01/2023)*:
   * **Response:** Partial, inadequate response (PHQ-9 plateaued at 16 without remission, now worsening).
   * **Tolerability / Adverse Effects:** Likely contributing to uncontrolled **Stage 2 hypertension** (noradrenergic pressor effect at doses $\ge 150\text{–}225\text{ mg/day}$), chronic constipation, focal hyperhidrosis, sicca symptoms, and REM sleep suppression/nightmares.
2. **Clonazepam 1 mg PO BID (2 mg/day total)** *(chronic active prescriptions throughout 2022–03/2023)*:
   * **Response / Tolerability:** High-dose chronic benzodiazepine therapy; persists alongside significant anxiety and is likely blunting affective recovery while worsening daytime somnolence, cognitive impairment, and sleep-disordered breathing.
3. **Bupropion (~2016 trial):**
   * **Response / Tolerability:** Discontinued due to **paradoxical sleepiness/sedation**; represents medication intolerance rather than a full therapeutic failure, though patient-reported sedation precludes its use as a first-line augmentation choice.
4. **Duloxetine (prior trial at 30 mg/day only):**
   * **Response / Tolerability:** **Subtherapeutic trial** (standard minimum antidepressant/analgesic target dose is $60\text{ mg/day}$). Does *not* count as an adequate failed antidepressant trial, though it belongs to the same SNRI class as her current full-dose venlafaxine XR.

### C. Medical Comorbidities, Labs, Vitals & Allergies Influencing Medication Selection
* **Cardiovascular & Cerebrovascular:**
  * **Uncontrolled Stage 2 Hypertension:** BP **169/92 mmHg** (and **167/97** on 12/05/2022), **153/113 mmHg** (03/25/2022), and **172/96 mmHg** (03/19/2022) despite amlodipine 5 mg daily. Oral minoxidil 2.5 mg daily was also started 02/02/2023 by dermatology (potential orthostatic/fluid retention effects).
  * **Prior Punctate Left Thalamic Infarct / Suspected TIA (10/2022 note):** Associated with right facial/arm numbness; on aspirin 81 mg and rosuvastatin 10 mg daily.
* **Neurologic & Chronic Pain Syndromes:**
  * **Left Cavernous Sinus Meningioma:** Stable on imaging ~1 year ago; follow-up MRI with FIESTA sequence currently under discussion.
  * **Suspected Left V1/V2 Trigeminal Neuralgia (03/2023):** Severe lancinating left nasal pain triggered by cold airflow (sleeps with a paper towel over nose/mouth). Primary care/consultants recently discussed starting **carbamazepine 100 mg BID**—which poses **critical allergy cross-reactivity and CYP3A4 drug-interaction hazards** (detailed below).
  * **Additional Pain/Structural Issues:** Exposed mandibular dental implants with left alveolar cortical defect and chronic jaw pain, severe nasal septal deviation/internal valve collapse (awaiting combined septoplasty + mandibular biopsy), chronic migraine, scoliosis, and cervical/lumbar radiculopathy.
* **Endocrine, GI, Autoimmune & Hematologic:**
  * **Subclinical Hypothyroidism (`E03.8`):** TSH **3.16–3.32 uIU/mL** (12/05/2022); levothyroxine increased by Endocrinology from 25 mcg to **50 mcg QAM** on 12/14/2022 (repeat TSH overdue).
  * **Adrenal Nodule / Unspecified Adrenocortical Insufficiency Codes (`E27.9`, `E27.40`):** Random serum cortisol 23.7 ug/dL (03/2022), aldosterone 15 ng/dL, plasma renin activity 0.9 ng/mL/h (12/2022).
  * **Severe Constipation / IBS-C & History of Melena/GERD:** Requires prucalopride 1 mg daily (5-HT4 agonist), senna 8.6 mg BID, dicyclomine 10 mg QID PRN, omeprazole 40 mg BID, and sucralfate PRN.
  * **Sjögren Syndrome (`M35.00`) & Bilateral Dry Eye Syndrome:** Strong contraindication to anticholinergic psychotropics.
  * **Resolved Iron Deficiency:** Ferritin improved from 10 ng/mL (09/2022) to **116.01 ng/mL** (12/06/2022) on Q48H ferrous sulfate; Hgb **13.59 g/dL**.
* **Baseline Organ & Metabolic Labs:** Creatinine **1.00 mg/dL**, **eGFR 63 mL/min/1.73m²** (12/06/2022 — mildly reduced renal reserve), Na 139–140 mmol/L, K 4.3–4.36 mmol/L, Ca 9.18 mg/dL, ALT 24–25 U/L, AST 32 U/L. Metabolic labs from 10/29/2021 (overdue): HbA1c **4.9%**, Total Cholesterol **222 mg/dL**, LDL **138 mg/dL**, HDL 53 mg/dL, Triglycerides 78 mg/dL. Weight/BMI missing in EHR.
* **CRITICAL ALLERGY FINDING (Discrepancy Between Progress Notes and Structured EHR Banner):**
  * Structured EHR `AllergyIntolerance` list is empty (*"not-documented"*), **but** clinical progress notes (12/29/2022, 02/02/2023, 02/16/2023) explicitly document:
    1. **Phenytoin (Dilantin): ANAPHYLAXIS**
    2. **Cortisone: Rash**
    3. **Latex: Rash and difficulty breathing**
    4. **Adhesives: Pruritus/itching**

---

## 2. Evaluation of the Current Treatment Regimen

### A. Is the Current Antidepressant Optimized?
* **Dose & Duration at Target Ceiling:** Yes, **venlafaxine XR 225 mg/day** has been prescribed for at least 12 months and sits at the **maximum FDA-approved outpatient dose for MDD** ($75\text{–}225\text{ mg/day}$), providing dual 5-HT and NE reuptake blockade.
* **Why Dose Escalation Above 225 mg/day Is Contraindicated:** Off-label escalation to $300\text{–}375\text{ mg/day}$ is **clinically unsafe and contraindicated** in this patient due to dose-dependent noradrenergic vasoconstriction in the setting of **uncontrolled Stage 2 hypertension (BP 169/92 mmHg)** and a **prior left thalamic infarct**, as well as worsening constipation and sicca symptoms.
* **Mandatory Adherence Verification ("Pseudo-Resistance" Check):** The 03/01/2023 refill encounter noted a last internal venlafaxine refill date of 03/16/2022 (suggesting either outside pharmacy fills or intermittent nonadherence), and the regimen requires taking two separate capsules (150 mg + 75 mg) amidst >20 medications. Before labeling pure pharmacodynamic non-response, continuous daily intake must be confirmed via pharmacy fill audit (SureScripts/external pharmacy) and patient interview.

### B. Modifiable Factors Contributing to Apparent Treatment Resistance
1. **Heavy Sedating, Depressogenic & Anticholinergic Polypharmacy:** The patient is concurrently prescribed **clonazepam 1 mg BID (2 mg/day)**, **baclofen 10 mg TID (30 mg/day)**, **acetaminophen-codeine (Tylenol #3) 300-30 mg Q8H PRN**, **promethazine 25 mg Q8H PRN**, **dicyclomine 10 mg QID PRN**, and **duplicate daily H1-antihistamines (cetirizine 5 mg daily + loratadine 10 mg QHS)**. This cumulative CNS depressant and anticholinergic load directly worsens anergia, hypersomnia, cognitive slowing, dysphoria, constipation, and sleep apnea.
2. **Severe Unresolved Sleep-Wake Pathology:** Untreated OSA/nocturnal hypoxia and profound sleep-wake irregularity (24-hour hypersomnia bouts vs. 48-hour insomnia) perpetuate PHQ-9 sleep, energy, and concentration deficits (accounting for 8 of her 16 PHQ-9 points in Nov 2022).
3. **Unrelieved Craniofacial/Neuropathic & Musculoskeletal Pain:** Suspected trigeminal neuralgia, exposed mandibular implants with cortical bone defect, chronic nasal airway obstruction, and spine radiculopathy drive chronic HPA-axis stress and hopelessness.
4. **Incomplete Endocrine Verification:** Levothyroxine was increased to 50 mcg daily in mid-December 2022, but no follow-up TSH/Free T4 has been obtained to verify optimal euthyroid status (target TSH ~1.0–2.5 uIU/mL in TRD).
5. **Social Isolation & Heavy Tobacco Use:** Homebound living alone and 45 pack-year smoking (which induces CYP1A2 and increases vascular/inflammatory burden).

### C. Contraindications & Precautions for Augmentation Strategies
* **CRITICAL WARNING — Avoid Carbamazepine / Oxcarbazepine:** The primary team recently considered **carbamazepine 100 mg BID** for suspected trigeminal neuralgia. Carbamazepine is:
  1. **Medically hazardous due to her documented PHENYTOIN ANAPHYLAXIS** (~25–30% cross-reactivity risk among aromatic anticonvulsants—phenytoin, carbamazepine, oxcarbazepine, lamotrigine—for severe systemic hypersensitivity/DRESS/anaphylaxis).
  2. **A potent CYP3A4/P-gp inducer** that reduces serum levels of **aripiprazole, brexpiprazole, quetiapine, lurasidone, and clonazepam by 50–70%**, causing augmentation failure.
* **Avoid Sedating, Anticholinergic, or Orthostatic Agents:** **Quetiapine, mirtazapine, olanzapine, and TCAs** should be avoided due to severe baseline hypersomnolence, Sjögren syndrome, severe constipation (requiring prucalopride), and orthostatic hypotension risk (compounded by amlodipine + oral minoxidil).
* **Avoid Psychostimulants / Pressor Agents Initially:** **Methylphenidate, amphetamines, and intranasal esketamine** are contraindicated while blood pressure remains uncontrolled (~169/92 mmHg) with a history of thalamic stroke (and chronic nasal obstruction for esketamine).
* **Renal & Serotonergic Precautions:** Baseline eGFR is **63 mL/min/1.73m²** (requires cautious dosing/monitoring if lithium or gabapentinoids are used). Concomitant venlafaxine 225 mg + prucalopride + codeine + promethazine + aspirin warrants monitoring for serotonergic side effects, hyponatremia/SIADH, and upper GI bleeding (history of melena, protected by omeprazole BID).

---

## 3. Medication Augmentation Plan

### Pre-Initiation Safety & Baseline Workup
1. **Update EHR Structured Allergy List Immediately:** Enter Phenytoin (Anaphylaxis), Cortisone (Rash), Latex (Rash/Dyspnea), and Adhesives (Pruritus).
2. **Verify Venlafaxine XR 225 mg Adherence:** Audit pharmacy dispense history and confirm consistent morning administration with food.
3. **Baseline Measurements:** Repeat PHQ-9, GAD-7, and Columbia-Suicide Severity Rating Scale (C-SSRS); document baseline weight/BMI and seated/standing BP & HR; order **TSH with Free T4**, **BMP**, **HbA1c / fasting glucose**, and **fasting lipid panel** (last lipids/A1c were 10/2021).

---

### A. First-Line Augmentation Agent: **Aripiprazole (Abilify)**
* **Clinical Rationale:**
  * **Gold-Standard Evidence in Older-Adult Venlafaxine-Refractory MDD:** FDA-approved adjunctive MDD therapy supported by robust randomized controlled data specifically augmenting venlafaxine XR in older adults (e.g., *IRL-GREY* trial, showing significant remission benefit and rapid improvement in anhedonia and motivational energy).
  * **Comorbidity Match:** Partial $\text{D}_2/\text{5-HT}_{1\text{A}}$ agonism and $\text{5-HT}_{2\text{A}}$ antagonism confers a **non-sedating / mildly activating** profile (ideal for her profound fatigue and hypersomnia), **minimal anticholinergic or constipating burden** (safe in Sjögren's and IBS-C), **blood pressure neutrality** (safe with Stage 2 HTN/prior stroke, unlike stimulants), and **favorable metabolic profile** compared with quetiapine/olanzapine. Unaffected by cigarette-smoking CYP1A2 induction.
* **Dosing & Titration Schedule:**
  * **Days 1–14 (Initiation):** Start **Aripiprazole 2 mg PO once daily in the morning** (morning dosing minimizes insomnia and assists daytime wakefulness). Continue **Venlafaxine XR 225 mg PO daily**.
  * **Week 2 Assessment & First Titration:** Evaluate tolerability (specifically screening for **akathisia/inner restlessness**, tremor, insomnia, GI upset, or orthostasis) and repeat PHQ-9.
    * If showing clear early improvement at 2 mg/day, maintain **2 mg PO QAM**.
    * If well tolerated with partial/minimal response, increase to **5 mg PO once daily in the morning**.
  * **Week 4–6 Optimization:** Reassess PHQ-9/GAD-7 at Weeks 4 and 6. Optimal geriatric/adult adjunctive target range is **2–5 mg/day**. If tolerated without akathisia but depressive symptoms remain moderately severe at Week 6, may titrate carefully to **7.5–10 mg PO QAM** (maximum recommended adjunctive dose in a 64-year-old is **10 mg/day**; higher doses rarely add antidepressant efficacy and substantially increase extrapyramidal/akathisia risk).
* **Monitoring Schedule:**
  * **Weeks 2, 4, 8, and 12:** PHQ-9, GAD-7, C-SSRS, clinical akathisia assessment (distinguishing akathisia from anxiety or PHQ-9 item 8 restlessness), BP/HR, weight.
  * **Baseline, Week 12, then Annually:** Fasting glucose/HbA1c, fasting lipid panel, BMP, and Abnormal Involuntary Movement Scale (AIMS) screening for tardive dyskinesia.

---

### B. Alternative Augmentation Options (If Aripiprazole Is Not Tolerated or Ineffective)

1. **Alternative 1 (Preferred if Akathisia / Restlessness Develops on Aripiprazole): Brexpiprazole (Rexulti)**
   * **Rationale:** FDA-approved for adjunctive MDD; lower intrinsic $\text{D}_2$ partial agonist activity and stronger $\text{5-HT}_{1\text{A}}/\text{5-HT}_{2\text{A}}$ affinity results in ~50% lower akathisia incidence than aripiprazole while preserving low anticholinergic and low sedative liability.
   * **Titration:** Start **0.5 mg PO QAM** for 7 days $\rightarrow$ increase to **1 mg PO QAM** for Weeks 2–3 $\rightarrow$ titrate to target **1.5–2 mg PO QAM** (max 2–3 mg/day) based on response and tolerability.

2. **Alternative 2 (Preferred if Dopamine Partial Agonists Are Ineffective or Declined): Liothyronine ($\text{T}_3$ / Cytomel) *or* Low-Dose Lithium Carbonate**
   * **Option 2A — Liothyronine ($\text{T}_3$):** Strong *STAR\*D* Level-2 augmentation evidence and particularly rational given her **subclinical hypothyroidism, anergia, and hypersomnia**. Coordinate directly with Endocrinology once repeat TSH/FT4 is resulted and BP is stabilized:
     * Obtain baseline **12-lead ECG**. Start conservatively at **12.5 mcg PO QAM** (given age 64, HTN, prior stroke, and history of palpitations); if tolerated without tachycardia/BP rise, increase after 2–4 weeks to target **25 mcg PO QAM**. Monitor TSH, Free $\text{T}_4$, Total $\text{T}_3$, HR, and BP at 4–6 weeks.
   * **Option 2B — Low-Dose Lithium Carbonate:** Gold-standard augmentation for TRD with anti-suicidal neuroprotection, zero sedation, and no hypertensive effect.
     * Start **150 mg PO QHS** for 7 days $\rightarrow$ increase to **300 mg PO QHS**, targeting a conservative geriatric-safe adjunctive 12-hour serum trough of **0.4–0.6 mEq/L** (typically 300–450 mg/day).
     * *Precautions:* Check lithium trough, creatinine/eGFR, calcium, and TSH 5–7 days after each dose adjustment, then q3 months. Given baseline **eGFR 63 mL/min/1.73m²** and subclinical hypothyroidism, avoid NSAIDs, thiazide diuretics, and dehydration.

3. **Alternative 3 (Targeted Wake-Promoting Augmentation After Sleep Study & BP Control): Modafinil (Provigil) *(or Cautious Third-Line Bupropion XL Re-evaluation)***
   * Once the overnight in-lab PSG defines her sleep disorder and antihypertensive therapy brings BP $<140/90\text{ mmHg}$, **Modafinil 100 mg PO QAM** (titratable to 200 mg QAM) can serve as targeted augmentation for refractory depressive hypersomnia/fatigue.
   * *Note on Bupropion:* Because her ~2016 bupropion trial caused paradoxical sleepiness and high-dose venlafaxine + bupropion can synergistically elevate blood pressure, bupropion is **deferred to third-line** despite its potential benefit for 45 pack-year smoking cessation.

---

### C. Contingency Plans for Treatment Modification & Rational Deprescribing

1. **Antidepressant Switch Contingency (If Augmentation Fails at 6–8 Weeks or Hypertension Remains Refractory to Venlafaxine):**
   * Execute a **slow cross-taper off venlafaxine XR 225 mg/day** over 6–8+ weeks (e.g., $225 \rightarrow 187.5 \rightarrow 150 \rightarrow 112.5 \rightarrow 75 \rightarrow 37.5\text{ mg}$, as venlafaxine causes severe withdrawal symptoms if tapered rapidly) onto **Vortioxetine (Trintellix)** ($5\text{ mg daily} \times 1\text{–}2\text{ weeks} \rightarrow 10\text{–}20\text{ mg daily}$; multimodal serotonergic agent with strong pro-cognitive efficacy in older adults, BP neutrality, and minimal GI/sedative burden) or **Escitalopram** ($10\text{–}20\text{ mg daily}$; clean CYP interaction profile and BP neutral), while maintaining the augmentation agent.
   * *(Note on Duloxetine: Although prior duloxetine 30 mg was subtherapeutic, switching laterally from venlafaxine 225 mg to duloxetine 60 mg offers limited antidepressant advantage unless used specifically after BP control to consolidate chronic musculoskeletal/neuropathic pain therapy so codeine and baclofen can be discontinued.)*
2. **Parallel Deprescribing of Sedating / Depressogenic Medications (Essential for Remission):**
   * **Consolidate Antihistamines/Anticholinergics Now:** Stop duplicate H1 blocker use (discontinue either cetirizine 5 mg or loratadine 10 mg), minimize promethazine 25 mg PRN (strong anticholinergic/$\text{D}_2$ blocker that worsens sedation, EPS risk with aripiprazole, and sicca symptoms; substitute ondansetron PRN if needed with QT/serotonin awareness), and limit dicyclomine PRN.
   * **Gradual Benzodiazepine & Muscle Relaxant/Opioid De-escalation:** Once mood stabilizes on augmentation and neuropathic/jaw pain is addressed, initiate a collaborative, ultra-slow **clonazepam taper** (from 1 mg BID, reducing by **0.125–0.25 mg every 2–4 weeks**; never abruptly stop due to seizure risk) and taper **baclofen 10 mg TID** and **acetaminophen-codeine PRN**.
3. **Interventional Psychiatry Contingency (If Refractory to 2 Augmented Regimens):**
   * Evaluate for **Repetitive Transcranial Magnetic Stimulation (rTMS)**—**contingent upon Neurosurgery/Neuroradiology safety clearance** regarding distance/non-ferromagnetic status of her **left cavernous sinus meningioma** (confirming no intracranial ferromagnetic aneurysm clips/implants) and **mandibular titanium implants**.
   * **Intranasal Esketamine (Spravato)** is currently **contraindicated** due to uncontrolled Stage 2 hypertension, cerebrovascular infarct history, and severe chronic nasal obstruction/pending septoplasty.
4. **Safety & Crisis Contingency Plan:**
   * Given prior passive suicidal ideation (PHQ-9 item 9 = 1 in 02/2022), worsening depression, chronic lancinating facial pain (a known suicide risk amplifier), and living alone, review a formal safety plan at initiation, provide **988 Suicide & Crisis Lifeline** and 24/7 clinic urgent access, and instruct prompt evaluation for emergent suicidal ideation, severe restlessness/akathisia, mood switch, or focal neurologic symptoms.

---

## 4. Additional Care Needs, Identified Barriers, and Referrals

### A. Identified Barriers to Optimal Psychiatric & Medical Care
1. **Communication Breakdown & Call Fatigue:** The patient vacillates between declining portal messages and restricting phone outreach to a 30-minute daily window (voicemail instructs callbacks only between **2:30 PM and 3:00 PM**), became overwhelmed by repeated uncoordinated RN calls (demanded calls stop on 03/08/2023), and frequently misses outreach due to 24-hour hypersomnia episodes.
2. **Erosion of Trust, Specialty Fragmentation & Clinician Gender Preference:** She has experienced high distress across >7 specialty clinics (frustration with plastic surgery, confusion over ophthalmology and pain clinic referrals, expired PSG/surgical authorizations) and explicitly requested transfer to a **female primary care physician**.
3. **Severe Polypharmacy (>20 Active Medications) & Split-Capsule Regimen:** High pill burden increases nonadherence, drug-drug interactions, and iatrogenic somnolence.
4. **Homebound Social Isolation & Caregiver Burden:** Lives alone, rarely leaves home, experiences back pain aggravated by caring for animals, and faces impending dual surgery (septoplasty + mandibular biopsy).
5. **Unreconciled Life-Threatening EHR Allergy Banner:** Phenytoin anaphylaxis and latex/cortisone allergies are absent from structured EHR alerts, creating imminent prescribing and perioperative risk (especially with pending surgery and trigeminal neuralgia prescribing).

### B. Recommended Referrals & Care Coordination Plan
1. **Outpatient Psychiatry Longitudinal Co-Management:**
   * Establish ongoing telehealth psychiatry follow-up every **2–4 weeks** during titration (accommodating a **female psychiatrist** if preferred, and scheduling video visits or single-point-of-contact phone outreach strictly within her **after-2:00 PM / 2:30–3:00 PM** preferred window).
2. **Psychotherapy Continuation & Targeted Modality Adaptation:**
   * Continue active psychotherapy and coordinate with her therapist to integrate **Cognitive Behavioral Therapy for Chronic Pain (CBT-CP)** and **CBT for Insomnia/Depression (CBT-I)** to address pain catastrophizing, circadian dysregulation, behavioral activation at home, and future clonazepam tapering.
3. **Expedited Neurology Consultation (In Lieu of Pain Clinic, Aligning with Patient Preference):**
   * Urgent evaluation of suspected **left V1/V2 trigeminal neuralgia** and surveillance **MRI Brain with FIESTA sequence** for her **left cavernous sinus meningioma** (assessing whether cavernous sinus/Meckel's cave compression accounts for trigeminal symptoms).
   * **Explicit Inter-Specialty Alert to Neurology:** Avoid **carbamazepine/oxcarbazepine/phenytoin** due to **Phenytoin Anaphylaxis** cross-reactivity and **CYP3A4 induction** of aripiprazole; consider non-aromatic neuropathic options (e.g., gabapentin or pregabalin renally adjusted for eGFR 63, while tapering baclofen/codeine to avoid additive sedation).
4. **Sleep Medicine Follow-Up & In-Lab Polysomnography Completion:**
   * Ensure completion of the confirmed **overnight in-lab PSG (with $\text{TcCO}_2$ and bilateral arm leads)** (warn sleep lab of **adhesive pruritus and latex allergy** prior to electrode placement!) to definitively diagnose and treat OSA, nocturnal hypoventilation, or central hypersomnia.
5. **Clinical Pharmacy / Comprehensive Medication Management (CMM) Referral:**
   * Conduct full external pharmacy refill reconciliation, simplify dosing schedules, eliminate duplicate antihistamines, and assist PCP/Psychiatry in staged CNS-depressant deprescribing.
6. **Primary Care, Surgical Care Navigation & Tobacco Cessation:**
   * **PCP Continuity & HTN Optimization:** Expedite waitlisted transfer to a **female PCP**; intensify antihypertensive management (BP 169/92 mmHg; review interaction of amlodipine 5 mg, oral minoxidil 2.5 mg, and venlafaxine XR 225 mg) with home BP log review.
   * **Perioperative Navigation (ENT / OMFS / Pre-Op Anesthesia):** Consolidate communication through a single surgical navigator for her combined septoplasty + mandibular biopsy, ensuring **Latex and Phenytoin allergy alerts** are flagged for anesthesia.
   * **Smoking Cessation Program:** Offer behavioral cessation support and **nicotine replacement therapy (NRT)** (patch + lozenge/gum) for her 45 pack-year tobacco dependence.