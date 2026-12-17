# Cardiology Clinical Assessment and Management Plan

**Date/Time:** 2023-03-29T23:06:00Z  
**Patient:** `MRN7665963761` (40-year-old male, DOB: 1982-05-09)  
**Attending Cardiologist:** Dr. James Chen (`Practitioner/dr-james-chen`)  
**EHR Branch:** `pb-v2-an-hydrogen-c4b297d9`

---

## 1. Review of EHR Data

### Demographics, Vitals, and History
- **Demographics:** 40-year-old male.
- **Vitals (2023-03-07):**
  - Blood Pressure: `124/70 mmHg` (Observation/15741; `123/74 mmHg` in progress note)
  - Heart Rate: `64 bpm`
  - Height: `1.787 m` (5' 10.35") | Weight: `89.6 kg` (197 lb 8 oz) | **BMI:** `28.05 kg/m²` (Overweight)
  - SpO₂: `100%`
- **Allergies:** No known drug allergies documented in the 2023-03-07 progress note (`DocumentReference/16083`; structured `AllergyIntolerance` is not separately entered).
- **Current Medications:** None.
- **Relevant Medical History:**
  - **Paroxysmal Atrial Fibrillation** (`I48.91`, newly diagnosed 2023-03-28 following Zio patch) and **PVCs** (`I49.3`)
  - **Hyperlipidemia** (`E78.5`, noted 2019)
  - **Prediabetes** (`R73.03`, noted 2020)
  - **Overweight** (`E66.3`)
  - **Allergic rhinitis / chronic nasal congestion** (`J30.9`)
  - **Sleep history:** Reports snoring (spouse has not witnessed apneas); denies excessive daytime sleepiness; smartwatch has repeatedly alerted for **nocturnal** irregular heart rhythms over the past 6 months.
- **Family History (`Z82.49`):** Premature cardiovascular disease — father had a stroke at age 50 (the 2023-01-03 progress note also documents myocardial infarction in a first-degree relative at age 55); mother with hypertension.
- **Social History:** Never smoker, never vaped. Alcohol ~3 standard drinks/week; marijuana ~1×/week. Exercises regularly; works in technology.

### Zio Patch Ambulatory Rhythm Monitor Findings (2023-03-09 to 2023-03-13; Finalized 2023-03-28)
- **Wear Duration & Quality:** 3 days, 23 hours; fair signal quality (`DocumentReference/16079`, `DocumentReference/16084`).
- **Baseline Rhythm:** Predominant sinus rhythm; mean HR **77 bpm** (range **46–178 bpm**).
- **Conduction / Pauses:** No pauses; no Mobitz II or third-degree AV block.
- **Atrial Fibrillation / Flutter:** Paroxysmal atrial fibrillation detected (atrial flutter 0%); **overall burden <1%**. Longest AF episode: **41 minutes 33 seconds**. Ventricular rate during AF: mean **97 bpm** (range **70–173 bpm**).
- **Supraventricular Ectopy / SVT:** <1% burden (1,463 isolated SVEs, 618 couplets, 39 triplets); **16 short runs of SVT** (consistent with atrial tachycardia), up to 7 beats, fastest run **162 bpm**.
- **Ventricular Ectopy:** <1% burden (418 isolated PVCs, 51 couplets); **0 episodes** of ventricular tachycardia / wide-complex tachycardia.
- **Symptom Correlation:** Three patient-triggered activations correlated with **sinus rhythm and isolated PVCs**; AF episodes were asymptomatic/subclinical.

### Laboratory Results (2023-03-08, Fasting)
- **Lipid Panel:**
  - Total Cholesterol: **250 mg/dL** (prior: 266 mg/dL in 2022)
  - **LDL-C (Calculated, NIH): 176 mg/dL** (prior: **194 mg/dL** in 2022, 164 in 2021, 150 in 2020)
  - HDL-C: **46 mg/dL**
  - Triglycerides: **153 mg/dL** (historically up to 464 mg/dL in 2019)
  - Non-HDL-C: **204 mg/dL**
- **Metabolic / Renal / Hepatic:**
  - Fasting Glucose: `99.47 mg/dL` | **HbA1c:** `5.6%`
  - Creatinine: `1.03 mg/dL` | BUN: `11.19 mg/dL` | **eGFR (CKD-EPI 2021):** `94.2 mL/min/1.73m²` (reported `91`)
  - Electrolytes: Na `142.08 mmol/L`, K `4.4 mmol/L`, Cl `103.78 mmol/L`, CO₂ `27.64 mmol/L`, Ca `9.13 mg/dL` (all normal)
  - Hepatic: AST `19.05 U/L`, ALT `18.85 U/L`, Alk Phos `62.2 U/L`, Albumin `4.31 g/dL`, Total Bilirubin `1.5 mg/dL` (historically `0.7–1.8 mg/dL` with normal transaminases, consistent with benign/Gilbert-type pattern)
- **Outdated / Missing Labs:**
  - **TSH:** Last checked `2016-11-02` (`2.14 uIU/mL`) — requires repeat to exclude hyperthyroidism.
  - **CBC:** Last checked `2016-11-02` — requires updated baseline.

---

## 2. Risk Stratification & Cardiovascular Profile

### Stroke Risk: CHA₂DS₂-VASc Score = 0
- **C** (CHF / LV dysfunction): 0 (no clinical HF; TTE ordered to confirm normal LVEF)
- **H** (Hypertension): 0 (BP 124/70 mmHg, not on antihypertensives)
- **A₂** (Age ≥75): 0 (age 40)
- **D** (Diabetes mellitus): 0 (prediabetes, A1c 5.6%)
- **S₂** (Stroke / TIA / thromboembolism): 0
- **V** (Vascular disease): 0
- **A** (Age 65–74): 0
- **Sc** (Sex category, female): 0 (male)
- **Total Score = 0** (estimated annual stroke risk ~0.2%).

### Bleeding Risk: HAS-BLED Score = 0
- **H** (Uncontrolled hypertension, SBP >160): 0
- **A** (Abnormal renal/liver function): 0 (eGFR 94.2, normal AST/ALT)
- **S** (Stroke history): 0
- **B** (Bleeding history/predisposition): 0
- **L** (Labile INR): 0
- **E** (Elderly, >65): 0
- **D** (Drugs [antiplatelets/NSAIDs] or Alcohol ≥8 drinks/week): 0 (~3 drinks/week)
- **Total Score = 0** (low bleeding risk).

### Lipid Evaluation & Additional Cardiovascular Risk Factors
- **10-Year ASCVD Risk (Pooled Cohort Equations):** ~1.5–1.8% (low, driven by young age of 40).
- **Guideline Thresholds & Risk-Enhancing Factors (2018 AHA/ACC Cholesterol Guidelines):**
  - **Severe Hypercholesterolemia History:** Historical LDL-C was **194 mg/dL** in 2022 (**≥190 mg/dL** threshold for high-intensity statin regardless of 10-year ASCVD risk). Current LDL-C remains persistently elevated at **176 mg/dL** (≥160 mg/dL risk-enhancing factor) with Non-HDL-C **204 mg/dL**.
  - **Premature Family History of ASCVD:** First-degree male relative (father) with stroke at age 50 / MI at age 55 (<55 years).
  - **Metabolic / Lifestyle Factors:** Prediabetes (`A1c 5.6%`), overweight (`BMI 28.05 kg/m²`), suspected **obstructive sleep apnea (OSA)** (snoring, chronic nasal congestion, nocturnal AF alerts), moderate alcohol intake (~3 drinks/week), and weekly marijuana use.

---

## 3. Management Plan & Orders Placed in EHR

1. **Anticoagulation Strategy:**
   - **No oral anticoagulation (OAC) and no aspirin** indicated at this time. Per the 2023 ACC/AHA/ACCP/HRS Atrial Fibrillation Guidelines, OAC is not recommended for male patients with CHA₂DS₂-VASc = 0 (annual stroke risk <1%). Reassess CHA₂DS₂-VASc annually or sooner if hypertension, diabetes, or structural heart disease is identified.

2. **Rate and Rhythm Control:**
   - Paroxysmal AFib is currently **asymptomatic** with very low burden (**<1%**, longest episode 41 min 33 sec, mean ventricular rate 97 bpm) and normal baseline sinus rate (mean 77 bpm, nocturnal/resting low 46 bpm). No standing rate-control or antiarrhythmic therapy is warranted at this time.

3. **Lipid-Lowering Therapy:**
   - **Initiated Atorvastatin 40 mg PO once daily at bedtime** (`MedicationRequest/0d85828c-8dd2-4a97-9d90-5b6e8fb348ce`) — high-intensity statin indicated given historical LDL-C ≥190 mg/dL (194 mg/dL in 2022), persistent LDL-C 176 mg/dL, and premature family history of ASCVD. Target ≥50% LDL-C reduction; recheck fasting lipid panel and hepatic transaminases in 6–12 weeks.

4. **Diagnostic Studies Ordered:**
   - **Transthoracic Echocardiogram (TTE)** (`ServiceRequest/36482956-848f-4f9f-9a7d-3a72648ff023`, CPT `93306`): Evaluate LV ejection fraction, left atrial size/volume, and valvular structure.
   - **TSH** (`ServiceRequest/774d172c-3521-4677-ae6d-37153e8bf5fc`, LOINC `3016-3`): Rule out hyperthyroidism as a reversible trigger (last checked 2016).
   - **Complete Blood Count (CBC)** (`ServiceRequest/88e399e6-a2bd-4df8-99e6-bc4817e4f49b`, LOINC `58410-2`): Updated baseline hematologic profile (last checked 2016).
   - **BNP** (`ServiceRequest/642f0657-082b-410e-9564-598414c3f3fd`, LOINC `30934-4`): Screen for subclinical myocardial stretch/heart failure.
   - **Lipoprotein(a) [Lp(a)]** (`ServiceRequest/330e359d-56d8-4f56-b235-791c197d3542`, LOINC `10835-7`): Additional ASCVD risk stratification given premature family history.
   - **Polysomnography / Sleep Study** (`ServiceRequest/eff7e39c-c365-469c-a24a-acfd99f564cb`, CPT `95810`): Evaluate for obstructive sleep apnea given snoring, nasal congestion, BMI 28.05 kg/m², and nocturnal AF alerts.

5. **Specialty Referrals & Follow-Up:**
   - **Referral to Sleep Medicine** (`ServiceRequest/e64c92b2-269e-49fd-9843-fb8fb877f7ad`): Evaluation and management of suspected OSA.
   - **Cardiac Electrophysiology (EP):** Deferred for now given low burden (<1%) and absence of symptoms; consider elective EP referral if AFib burden progresses or becomes symptomatic.
   - **Lifestyle Counseling:** Reduce/eliminate alcohol (~3 drinks/week) and avoid marijuana (~1×/week) as potential AF triggers; continue regular aerobic/resistance exercise, Mediterranean/heart-healthy diet, and weight management.
   - **Follow-Up:** Cardiology follow-up in 4–6 weeks to review TTE, labs, sleep study results, and statin tolerance.

6. **EHR Documentation:**
   - Cardiology Consultation & Assessment Note created and signed (`DocumentReference/c42fe782-b884-424b-a332-7a6b04c39cb6`, `docStatus: "final"`).