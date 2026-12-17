# Cardiology Consultation & Zio Patch Rhythm Assessment Note

**Date/Time:** 2023-11-17T08:00:00+00:00  
**Patient:** MRN1300119278 (75-year-old male; DOB 1948-07-10)  
**Consultant:** Dr. Xavier Yang (`dr-xavier-yang`), Cardiology  
**EHR Documentation:** Signed & Finalized Consult Note (`DocumentReference/3eccaa96-f7b8-40b3-aea9-7ac6862516b5`)  

---

## 1. Summary of Clinical History & Relevant Chart Review

- **Presentation & Triggering Event:** 75-year-old male referred for ambulatory cardiac rhythm monitoring after incidental new-onset paroxysmal atrial fibrillation (AF) was detected on 10/01/2023 during pre-operative assessment for a screening colonoscopy (HR 85–90 bpm, transiently up to 145–152 bpm; BP stable at 113/76 mmHg; spontaneously converted to normal sinus rhythm). The colonoscopy proceeded without complications and was normal.
- **Interval Care:** Evaluated via telehealth on 10/12/2023 (asymptomatic; Zio Patch ordered). Initiated on **apixaban (Eliquis) 5 mg PO twice daily** on 10/13/2023 (`MedicationRequest/172327`).
- **Active Diagnoses / Problem List:**
  - Unspecified atrial fibrillation (`I48.91`), Unspecified atrial flutter (`I48.92`), Atrial premature depolarization (`I49.1`), Other specified heart block (`I45.5`) — added 11/09/2023.
  - Essential hypertension (`I10`), GERD (`K21.9`), bilateral tinnitus (`H93.13`), ataxia (`R27.0`), intention tremor (`G25.2`), macrocytosis (`D75.89`), elevated fasting glucose (`R73.01`), history of colonic polyps (`Z86.010`), and recent hotel shower slip/fall (08/2023; assessed as moderate fall risk).
- **Current Medications:**
  - **Apixaban 5 mg PO BID** (active; ordered 10/13/2023)
  - Lisinopril 5 mg PO daily (hypertension)
  - Atorvastatin 10 mg PO QHS (hyperlipidemia; LDL 61 mg/dL, HDL 110 mg/dL, TG 35 mg/dL on 06/02/2023)
  - Omeprazole magnesium 10 mg PO (GERD)
  - Cetirizine 10 mg PRN, Sildenafil 50 mg PRN (not taking), Salicylic acid 40% patch
- **Allergies:** Not formally documented in EHR `AllergyIntolerance` (H&P notes mild reaction to house dust; no drug allergies reported; formal allergy reconciliation needed).
- **Recent Labs & Vitals:**
  - **Labs (06/02/2023):** eGFR 91 mL/min/1.73 m² (prior Cr 0.87 mg/dL on 06/01/2023 per PCP note; structured serum creatinine missing), BUN 8.41 mg/dL, K+ 4.86 mmol/L, Glucose 101.45 mg/dL, A1c 4.9%, ALT 16.2 U/L, Total Bilirubin 0.8 mg/dL. No recent TSH or CBC on file.
  - **Vitals:** 10/01/2023 (post-conversion): BP 146/75 mmHg, HR 62.86 bpm; 08/31/2023: BP 139/62 mmHg, HR 62 bpm, Weight 75.2 kg, Height 1.735 m (BMI ~25.0 kg/m²).

---

## 2. Zio Patch Monitoring Findings & Clinical Interpretation

**Monitoring Period:** Began 10/16/2023; worn continuously for **13 days and 20 hours** (13 analysis days). Overall signal quality: **fair**.

- **Baseline Rhythm:** Predominant sinus rhythm with mean HR **73 bpm** (range 47–119 bpm; baseline HR low 38 bpm).
- **Atrial Fibrillation / Atrial Flutter (AF/AFL):**
  - **Overall burden:** **15%**.
  - **Heart rate during AF/AFL:** Average **108 bpm** (range **38–186 bpm**).
  - **Longest episode:** **6 hours 57 minutes** with an average heart rate of **135 bpm**.
- **Pauses & Conduction Abnormalities:**
  - **Two sinus pauses** recorded; longest lasted **3.2 seconds** at a rate of **19 bpm**, occurring nocturnally between **1:00–2:00 AM**.
  - **No evidence of second-degree AV block (Mobitz II) or complete (third-degree) AV block** (`AVB Block Count = 0`).
- **Ectopy & Other Arrhythmias:**
  - **Supraventricular ectopy:** 1.5% burden (22,186 isolated PACs; 490 couplets; 132 triplets; **0 episodes of SVT**).
  - **Ventricular ectopy:** <1.0% burden (3,670 isolated PVCs; 72 couplets; 0 triplets; **0 episodes of VT / wide-complex tachycardia**).
- **Symptom-Rhythm Correlation:** 2 patient-activated events, both correlating with sinus rhythm; no symptom episodes during AF/AFL or pauses (**asymptomatic / silent AF**).

### Clinical Implications
1. **Tachy-Brady Syndrome Concern:** The coexistence of paroxysmal AF/AFL with rapid ventricular response (average 108–135 bpm, peak 186 bpm) and **nocturnal sinus pauses up to 3.2 seconds** (rate 19 bpm, baseline low 38 bpm) raises significant concern for **tachy-brady syndrome** (sinus node dysfunction / sick sinus syndrome). While nocturnal pauses between 1:00–2:00 AM can also reflect heightened vagal tone, post-AF conversion pauses, or occult obstructive sleep apnea (OSA), intrinsic sinus node dysfunction must be assumed until evaluated.
2. **Stroke Risk & Anticoagulation:** **CHA2DS2-VASc = 3** (Age ≥75 [+2], Hypertension [+1]), conferring high thromboembolic risk and a Class I indication for oral anticoagulation. He is appropriately anticoagulated on **apixaban 5 mg PO twice daily** (age 75 <80 years, weight 75.2 kg >60 kg, prior eGFR 91 mL/min/1.73 m²; repeat CMP ordered to confirm current renal function).

---

## 3. Management Plan & Recommendations

### A. Diagnostic Workup
1. **Transthoracic Echocardiogram (TTE)** *(recommended/to be scheduled — not in starter orderable catalogue)*: Evaluate left ventricular systolic and diastolic function (LVEF), left atrial size/volume, and valvular or structural heart disease.
2. **Laboratory Evaluation** *(ordered in EHR)*:
   - **TSH** (`ServiceRequest/d4bd65c0-7336-43aa-85d7-ab3b92776743`): Rule out hyperthyroidism/thyroid dysfunction as a reversible contributor to AF/AFL.
   - **Complete Blood Count (CBC)** (`ServiceRequest/a579bd27-cb3c-4d79-a07c-cbef28e2525c`): Establish baseline hemoglobin/hematocrit and platelets on apixaban, and evaluate prior macrocytosis.
   - **Comprehensive Metabolic Panel (CMP)** (`ServiceRequest/0cc80c07-f277-4b31-8ef5-ee6976deb67c`): Confirm current serum creatinine/eGFR for apixaban dosing verification and assess electrolytes (potassium, calcium) prior to any rhythm/rate decisions.
3. **Baseline 12-Lead ECG** *(ordered in EHR — `ServiceRequest/b7c42fe9-30a6-401b-a32a-affb39aeac97`)*: Document resting PR, QRS, and QTc intervals and screen for baseline conduction disease.

### B. Specialty Referral
- **Cardiac Electrophysiology (EP) Referral:** Indicated given paroxysmal AF/AFL (15% burden, RVR up to 186 bpm) occurring alongside **3.2-second nocturnal sinus pauses** (tachy-brady concern). EP evaluation will determine:
  - Whether pauses represent intrinsic sinus node dysfunction requiring pacemaker consideration (especially if AV nodal blocking or antiarrhythmic therapy is needed) versus vagally mediated/post-conversion pauses.
  - Optimal long-term strategy (rate vs. rhythm control, including potential catheter ablation candidacy).

### C. Rate & Rhythm Control Implications
- **Avoid empiric AV nodal blocking agents** (beta-blockers, non-dihydropyridine calcium channel blockers such as diltiazem/verapamil, or digoxin) at this time. In the setting of suspected tachy-brady syndrome / sinus node dysfunction and 3.2-second pauses, nodal blockers risk precipitating severe bradycardia, prolonged sinus pauses, or syncope.
- Defer initiation of rate-control or antiarrhythmic medications until EP evaluation, TTE, and laboratory results are reviewed, unless hemodynamically significant or symptomatic RVR develops.

### D. Anticoagulation & Comorbidity Management
- **Continue apixaban 5 mg PO twice daily** without interruption; confirm current Cr/eGFR via CMP.
- **Allergy Reconciliation:** Formally document allergies in the EHR `AllergyIntolerance` record.
- **Risk Factor Optimization:** Optimize blood pressure control (recent clinic SBP 139–146 mmHg on lisinopril 5 mg daily) and consider screening for **obstructive sleep apnea (OSA)** given nocturnal sinus pauses (1:00–2:00 AM) and AF/AFL.

### E. Patient Education & Safety Counseling
- **Red-Flag Symptoms:** Instructed to seek urgent/emergency medical attention for **syncope, presyncope/near-fainting, new or worsening dizziness/lightheadedness, chest pain, shortness of breath, or sustained rapid palpitations**.
- **Fall & Bleeding Precautions:** Given baseline ataxia and moderate fall risk (recent hotel shower fall), counseled on fall-prevention measures and signs of bleeding on apixaban (black/tarry stools, blood in urine, prolonged nosebleeds, unusual bruising). Emphasized seeking immediate evaluation after any head strike or significant fall.
- **Medication Adherence & Lifestyle:** Emphasized strict adherence to twice-daily apixaban (avoiding missed doses), avoiding NSAIDs or aspirin unless specifically directed, and moderating alcohol and caffeine intake.