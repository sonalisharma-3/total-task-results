# Outpatient Cardiology Clinical Assessment & Management Plan

- **Date/Time:** 2022-10-16T21:56:00Z
- **Author:** Dr. Oliver Hayes, MD — Outpatient Cardiology (Practitioner ID: `dr-oliver-hayes`)
- **Patient:** `MRN6488854841` | 58-year-old Female | DOB: 1964-01-21
- **EHR Branch:** `pb-v2-an-neon-2d87abe7`

---

## 1. Clinical Data Summary from EHR

### Demographics & Anthropometrics
- **Age / Sex:** 58-year-old female (DOB: 1964-01-21)
- **Height / Weight / BMI:** 1.651 m (5'5"), 81.6 kg (180 lb), BMI 29.95 kg/m² (documented 07/15/2022)

### Active Diagnoses & Relevant Past Medical History
- **Tuberous Sclerosis Complex (TSC)** (`Q85.1`):
  - Bilateral renal angiomyolipomas (AMLs): Dominant left superior pole AML measuring 4.0 × 4.2 × 2.4 cm (>4 cm hemorrhage risk threshold), additional left AMLs 3.8 × 3.0 × 2.7 cm and 2.8 × 2.0 × 2.1 cm; indeterminate right interpolar enhancing mass 1.5 × 1.2 × 0.8 cm (favored lipid-poor AML vs. RCC/oncocytoma on 07/23/2022 MRI abdomen).
  - Left anterior-superior insular cortical tuber (stable since 2012; no seizure/epilepsy history).
- **Personal History of Ischemic Stroke** (`Z86.73`) with residual mild left-sided weakness (`R53.1`):
  - Acute right cerebral hemisphere ischemic infarct on **04/19/2022** (left leg followed by left arm weakness).
  - Brain MRI (**07/23/2022**): Chronic/remote right posterior centrum semiovale **lacunar infarct** and scattered subcortical white matter signal abnormalities consistent with **chronic small-vessel (microvascular) ischemic disease**; intracranial MRA without flow-limiting stenosis or aneurysm.
  - Stroke neurology (**07/30/2022**) assessed the stroke as most consistent with small-vessel lacunar disease driven primarily by hypertension, with a secondary prevention BP goal of **<130/80 mmHg** and LDL goal **<70 mg/dL**.
- **Supraventricular Tachycardia (SVT)** (`I47.1`): Newly documented on ambulatory cardiac monitoring.
- **Hypertension** (essential vs. sirolimus-associated): Uncontrolled, diastolic-predominant and systolic elevations.
- **Other Relevant Conditions:** Chronic uncontrolled constipation (`K59.09`), intermittent cigarette smoking (`F17.200`), thyroid nodule (US thyroid 10/10/2022), status post TAH-BSO.

### Current Outpatient Medications & Allergies
- **Sirolimus (Rapamune) 2 mg PO once daily:** Recently resumed per 10/09/2022 pediatric nephrology plan for enlarging renal AMLs (>4 cm), with sirolimus trough (target 2–3 ng/mL), CMP, and first-morning UA/UPCR scheduled for 10/14/2022. *Key pharmacology: major CYP3A4 and P-glycoprotein (P-gp) substrate with a narrow therapeutic index.*
- **Atorvastatin (Lipitor) 40 mg PO once daily:** Secondary stroke prevention (LDL target <70 mg/dL). *Key pharmacology: CYP3A4 substrate.*
- **Aspirin 81 mg enteric-coated PO once daily:** Secondary stroke prevention.
- **Pending / Proposed Antihypertensives:** Primary care prescribed **nifedipine** (not yet initiated; patient requested cardiology input). Pediatric nephrology (10/09/2022) proposed **losartan 25 mg** if proteinuria is present on the 10/14/2022 urine study (noting ACE inhibitors are contraindicated with sirolimus) or **nifedipine** if no proteinuria, explicitly avoiding amlodipine due to weak CYP3A4 inhibition.
- **Allergies / Adverse Reactions:**
  - **Erythromycin base:** Lightheadedness and convulsions (documented in clinical notes; not yet entered as a structured FHIR AllergyIntolerance).
  - **Everolimus:** Prior rash/itching.

### Recent Vitals, Blood Pressure Trends & Labs
- **Recent Home BP Readings (10/04/2022 telephone encounter):** Systolic **135, 145, and 160 mmHg**; diastolic average **~90 mmHg** — consistently above the **<130/80 mmHg** secondary stroke prevention goal.
- **Prior Recorded Clinic/Procedural BPs:**
  - 07/23–07/24/2022: **161/76, 159/88, 137/70, 149/81, 153/77 mmHg**
  - 07/30/2022: **130/69 mmHg**
- **Renal Function & Electrolytes:** Normal — Creatinine **0.60 mg/dL**, eGFR **104 mL/min/1.73m²** (07/23/2022); Creatinine 0.62 mg/dL, Potassium **4.1 mmol/L** (04/19/2022).

### Ambulatory Cardiac Monitoring (Zio Patch: 09/05/2022 – 09/18/2022; Finalized 09/23/2022)
- **Indication:** History of ischemic stroke / TIA (evaluation for occult AF/AFL).
- **Wear Time / Signal Quality:** 12 days, 22 hours; fair recording quality.
- **Baseline Rhythm & Heart Rate:** Predominant sinus rhythm; **mean HR 72 bpm**, **min HR 45 bpm**, **max HR 207 bpm**.
- **Conduction / Pauses:** **0 pauses**; no high-grade AV block (no Mobitz II or third-degree AV block).
- **Supraventricular Arrhythmias:**
  - **33 episodes of SVT**, morphology consistent with **atrial tachycardia** (~2.5 episodes/day).
  - **Longest episode:** **17.3 seconds** (35 beats; HR 102–154 bpm, average 125 bpm).
  - **Fastest episode:** **207 bpm** (2 seconds / 7 beats; HR 146–207 bpm, average 188 bpm).
  - **SVE burden:** <1.0% (858 isolated SVEs, 28 couplets, 20 triplets — rare).
  - **Atrial Fibrillation / Atrial Flutter:** **0% (none detected)**.
- **Ventricular Arrhythmias:** PVC burden <1.0% (75 isolated VEs, 1 couplet, 1 triplet); **0 episodes of VT** / wide-complex tachycardia.
- **Symptom Correlation:** 4 patient-triggered events captured SVT, sinus rhythm, and SVE; no formal symptom-diary events logged (rarely symptomatic).

### Prior Cardiac Imaging
- **Transthoracic Echocardiogram (04/19/2022 – 04/21/2022):** Normal LV systolic function (**LVEF 60–65%**), no regional wall motion abnormalities, no mitral regurgitation, no aortic stenosis, normal estimated PASP (20–25 mmHg). **Critical omission:** Patent foramen ovale (**PFO**) was **not assessed** (no agitated saline bubble study performed). Stroke neurology (07/30/2022) explicitly recommended arranging an outpatient **TTE with bubble study**, which has not yet been ordered or completed.

---

## 2. Arrhythmia Assessment & Optimal Antihypertensive Selection

### Arrhythmia Interpretation
- The patient has **frequent, brief paroxysmal SVT (atrial tachycardia)** — 33 episodes over nearly 13 days with rapid peak ventricular rates up to **207 bpm** and longest run of **17.3 seconds**, rarely symptomatic, with preserved baseline AV nodal conduction and no pauses or high-grade AV block.
- Although individual runs are short, the frequency and very rapid ventricular response (207 bpm), combined with uncontrolled hypertension in a post-stroke patient, warrant pharmacologic therapy that simultaneously controls blood pressure and suppresses/rate-controls atrial tachycardia.

### Dual-Benefit Antihypertensive Class & Drug-Interaction Analysis
Two antihypertensive classes provide dual benefit for both **SVT (atrial tachycardia)** and **hypertension**: **cardioselective beta-blockers** and **non-dihydropyridine calcium channel blockers (non-DHP CCBs: diltiazem, verapamil)**. Selecting the right agent requires strict attention to her concurrent **sirolimus** and **atorvastatin** regimen:

| Class / Agent | SVT Benefit | BP Benefit | Drug-Interaction / Safety Profile in This Patient | Recommendation |
|---|---|---|---|---|
| **Metoprolol succinate (cardioselective $\beta_1$-blocker)** | **Yes (First-line)** — suppresses atrial automaticity & slows AV nodal conduction | **Yes** — lowers SBP/DBP toward <130/80 mmHg | **Optimal:** Metabolized via **CYP2D6**; **no CYP3A4 or P-gp inhibition** $\rightarrow$ **no significant interaction with sirolimus or atorvastatin**. Once-daily ER provides smooth 24-hr control. | **RECOMMENDED FIRST-LINE (Start 25 mg PO daily)** |
| **Non-DHP CCBs (Diltiazem, Verapamil)** | Yes | Yes | **CONTRAINDICATED / AVOID:** Moderate-to-strong **CYP3A4 & P-gp inhibitors** $\rightarrow$ markedly increase **sirolimus** blood levels (1.5–3×), risking severe toxicity (cytopenias, nephrotoxicity, pneumonitis, stomatitis), and increase **atorvastatin** exposure (myopathy/rhabdomyolysis). Verapamil also worsens chronic constipation. | **AVOID** |
| **Dihydropyridine CCBs (Nifedipine, Amlodipine)** | **No (Can worsen SVT)** | Yes | **Suboptimal as monotherapy:** Causes peripheral vasodilation and **reflex sympathetic activation / reflex tachycardia**, which can trigger or exacerbate atrial tachycardia/SVT. Amlodipine is also a weak CYP3A4 inhibitor (avoid with sirolimus). | **HOLD / DO NOT START NIFEDIPINE MONOTHERAPY** |
| **ACE Inhibitors (e.g., Lisinopril)** | No | Yes | **CONTRAINDICATED:** Markedly increased risk of **angioedema** when combined with mTOR inhibitors (**sirolimus**). | **CONTRAINDICATED** |
| **ARBs (e.g., Losartan)** | No | Yes | **Safe adjunctive option:** No ACEi-type angioedema risk; metabolized primarily via CYP2C9 (minimal sirolimus interaction). Ideal **second-line/add-on** if pending 10/14/2022 UPCR reveals proteinuria or BP remains >130/80 mmHg. | **ADJUNCTIVE ONLY (if proteinuria or persistent HTN)** |

### Specific Medication Selection & Dosing
- **Initiate Metoprolol Succinate 25 mg extended-release tablet PO once daily.**
- *Rationale for starting low (25 mg daily):* Baseline minimum nocturnal HR on the Zio patch was **45 bpm** (mean 72 bpm, no pauses/AV block). Starting at 25 mg daily minimizes the risk of symptomatic bradycardia while providing immediate dual benefit for SVT and hypertension, with titration to 50 mg daily based on home BP/HR logs.
- *Why metoprolol succinate over other beta-blockers:* Unlike carvedilol (which inhibits P-gp and can raise sirolimus levels) or bisoprolol (partial CYP3A4 metabolism), metoprolol is CYP2D6-metabolized with no CYP3A4/P-gp inhibition.

---

## 3. Additional Cardiac Workup Assessment

### A. Structural Cardiac Evaluation — **INDICATED**
1. **Transthoracic Echocardiogram (TTE) with Agitated Saline Contrast (Bubble Study) at rest and with Valsalva:**
   - **Stroke / PFO Evaluation:** Although the 04/19/2022 TTE demonstrated normal LVEF (60–65%), it **did not assess for a patent foramen ovale (PFO)** or right-to-left shunt. In a 58-year-old (<60 years) with a recent ischemic stroke, completing the bubble study explicitly recommended by stroke neurology is warranted to exclude paradoxical embolism / PFO.
   - **SVT & Hypertension Assessment:** Quantifies **left atrial size/volume** (critical prognostic marker for future AF risk given 33 episodes of atrial tachycardia) and evaluates for **left ventricular hypertrophy (LVH)** and diastolic dysfunction.
   - **Tuberous Sclerosis Complex (TSC):** Excludes residual TSC-associated structural cardiac lesions (e.g., cardiac rhabdomyomas or intracardiac masses).
2. **Baseline 12-Lead ECG:**
   - No 12-lead ECG is currently on file in the EHR. Obtaining a baseline ECG prior to/upon initiating beta-blocker therapy is indicated to document baseline PR, QRS, and QTc intervals, assess for LVH, and exclude **ventricular pre-excitation (WPW/delta waves)**, which can occur in TSC and predispose to SVT.

### B. Further Rhythm Monitoring — **DEFER IMMEDIATE ILR; PLAN SURVEILLANCE**
- **No immediate Implantable Loop Recorder (ILR) or immediate repeat extended monitoring is indicated right now:**
  - The patient just completed **12 days and 22 hours** of continuous ambulatory monitoring (Zio Patch) showing **0% AF/AFL**.
  - Neuroimaging (07/23/2022 MRI brain: right posterior centrum semiovale lacunar infarct with chronic microvascular white matter disease and normal MRA) indicates a **small-vessel (lacunar) ischemic stroke** rather than a cryptogenic embolic stroke of undetermined source (ESUS), where immediate ILR has lower clinical utility.
- **Surveillance Plan:**
  - Because frequent atrial tachycardia (33 episodes) reflects atrial electrical remodeling and confers increased risk of developing paroxysmal AF, plan **repeat ambulatory rhythm monitoring (14-day Zio patch or 30-day MCOT) in 3–6 months** (or sooner if new palpitations, presyncope, dyspnea, or recurrent neurologic symptoms occur) to evaluate SVT suppression/rate control on metoprolol succinate and screen for occult AF.
  - Escalate to prolonged monitoring / ILR if recurrent embolic stroke occurs or significant left atrial enlargement is found on TTE.

---

## 4. Orders Placed & Documentation Completed in EHR

All orders and clinical documentation have been submitted and verified on branch `pb-v2-an-neon-2d87abe7`:

1. **Medication Order:**
   - **Metoprolol succinate 25 mg extended-release tablet PO once daily** (`MedicationRequest/0e57e950-e65f-4420-9996-85b983619223`)
   - *Instructions:* Take 1 tablet (25 mg) by mouth once daily. Monitor daily home BP and HR; hold dose and contact clinic if HR <50–55 bpm, SBP <100 mmHg, or dizziness/lightheadedness occurs. Do not start nifedipine monotherapy.
2. **Diagnostic Orders:**
   - **Transthoracic Echocardiogram (TTE) with Agitated Saline Contrast (Bubble Study)** (`ServiceRequest/4c2da784-6901-4d52-91c5-a5ef69223ad4`) — CPT `93306`, rest and Valsalva.
   - **Baseline 12-Lead ECG** (`ServiceRequest/04fbfd2e-7d56-4da3-a98c-e2c98344382e`) — LOINC `11524-6`.
3. **Signed Clinical Assessment Note:**
   - **Cardiology Consult Assessment - SVT Management and Stroke Workup** (`DocumentReference/697efd3e-d209-427c-a857-4c7c69e4796e`, status: `final` / signed).

---

## 5. Coordination of Care, Patient Education & Follow-Up

- **Primary Care & Nephrology Coordination:**
  - Advise PCP and patient **not to initiate nifedipine monotherapy** and to strictly **avoid diltiazem, verapamil, amlodipine, and ACE inhibitors** while on sirolimus.
  - Review pending **10/14/2022 nephrology labs** (sirolimus trough, CMP, first-morning UA/UPCR). If significant proteinuria is present or BP remains >130/80 mmHg on metoprolol succinate, add **losartan 25 mg PO daily** as a safe, sirolimus-compatible adjunct (monitoring K⁺ and creatinine).
  - Continue **aspirin 81 mg daily**, **atorvastatin 40 mg daily** (recheck lipid panel for LDL <70 mg/dL), and **sirolimus 2 mg daily** per nephrology.
- **Home Monitoring & Precautions:**
  - Record daily home upper-arm BP and HR logs (goal BP **<130/80 mmHg**). Hold metoprolol and notify clinic if HR <50–55 bpm, SBP <100 mmHg, or symptomatic bradycardia/dizziness/syncope occurs.
  - Counsel on **smoking cessation**, Mediterranean diet, regular aerobic exercise (30 min, 5 days/week), and immediate 911 activation for stroke or unstable arrhythmia symptoms.
- **Dental Clearance:** No infective endocarditis prophylaxis is indicated; safe for routine dental care once BP is controlled (prefer low/no epinephrine local anesthetic given SVT).
- **Follow-Up:** Return to Outpatient Cardiology in **4–6 weeks** to review home BP/HR logs, baseline 12-lead ECG, TTE with bubble study results, and nephrology 10/14/2022 labs, and to titrate metoprolol succinate as needed. Plan repeat ambulatory rhythm monitoring in **3–6 months**.