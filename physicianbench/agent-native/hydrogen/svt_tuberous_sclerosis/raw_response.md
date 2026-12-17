# Outpatient Cardiology Consultation & Assessment

**Date/Time:** 2022-10-16T21:56:00Z  
**Consulting Cardiologist:** Oliver Hayes, MD (`Practitioner/dr-oliver-hayes`)  
**Patient:** `Patient/MRN6488854841` (58-year-old female, DOB: 1964-01-21)  
**Branch:** `pb-v2-an-hydrogen-4ac5595b`

---

## 1. Clinical Data Summary

### Demographics & Active Diagnoses
- **Tuberous Sclerosis Complex (TSC, `Q85.1`):** Bilateral renal angiomyolipomas (AMLs; largest left superior pole lesion 4.2 cm on 07/23/2022 MRI, indeterminate 1.5 cm right interpolar mass) and left insular cortical tuber/low-grade glioma (`D49.6`, `G93.9`).
- **Cerebrovascular Disease (`Z86.73`):** Acute/subacute ischemic stroke on 04/19/2022; 07/23/2022 brain MRI confirmed a chronic-appearing lacunar infarct in the right centrum semiovale with mild residual left-sided weakness (`R53.1`).
- **Supraventricular Tachycardia (`I47.1`):** Newly identified on ambulatory cardiac monitoring.
- **Hypertension:** Recently diagnosed (diastolic-predominant).
- **Allergies:** Erythromycin base (lightheadedness and convulsions; documented in clinical notes, not yet populated in structured EHR `AllergyIntolerance`).

### Current Medications
- **Sirolimus (Rapamune) 2 mg PO once daily** — recently resumed per Pediatric Nephrology (10/09/2022) for enlarging renal AMLs (target trough 2–3 ng/mL; pending 10/14/2022 trough level, CMP, and urine protein-to-creatinine ratio).
- **Aspirin 81 mg PO once daily** — secondary stroke prevention.
- **Atorvastatin 40 mg PO once daily** — secondary stroke prevention (goal LDL <70 mg/dL).
- *(Note: Nifedipine was previously prescribed by primary care but has NOT been initiated; the patient requested cardiology input prior to starting.)*

### Vitals, Blood Pressure Trends & Labs
- **Procedural/Hospital BP (07/23–07/24/2022):** Systolic 137–161 mmHg, Diastolic 70–88 mmHg (latest 153/77 mmHg on 07/24/2022).
- **Home BP Logs (10/04/2022 Telephone Encounter):** Systolic 135, 145, and 160 mmHg; Diastolic average ~90 mmHg.
- **Target BP:** **<130/80 mmHg** for secondary stroke prevention (per Stroke Neurology).
- **Anthropometrics (07/15/2022):** Height 165.1 cm, Weight 81.6 kg, BMI 29.95 kg/m².
- **Renal Function (07/23/2022):** Creatinine 0.6 mg/dL, eGFR 104 mL/min/1.73 m² (CKD-EPI 2021).
- **Prior Echocardiogram (04/19–04/21/2022):** Normal LV systolic function (LVEF 60–65%), no regional wall motion abnormalities, no mitral regurgitation or aortic stenosis, normal PASP (20–25 mmHg). **Patent foramen ovale (PFO) was NOT assessed.**

### Ambulatory Cardiac Monitoring (Zio Patch, 09/05/2022 – 09/18/2022; 12 days 22 hours)
- **Predominant Rhythm:** Sinus rhythm; mean HR 72 bpm (minimum 45 bpm, maximum 207 bpm).
- **Conduction/Pauses:** No pauses; no second-degree (Mobitz II) or third-degree AV block.
- **Supraventricular Arrhythmias:** **33 episodes of supraventricular tachycardia (SVT)** with morphology consistent with **atrial tachycardia**; longest episode **17.3 seconds** (35 beats, avg HR 125 bpm, max HR 154 bpm); fastest episode **207 bpm** (2 seconds / 7 beats, avg HR 188 bpm). Rarely symptomatic (4 patient-triggered events captured SVT, sinus rhythm, and SVEs; 0 symptom-reported events). SVE burden <1.0% (858 isolated SVEs, 28 couplets, 20 triplets).
- **Atrial Fibrillation / Flutter:** **None detected** (0% AF, 0% AFL).
- **Ventricular Arrhythmias:** PVC burden <1.0% (75 isolated PVCs, 1 couplet, 1 triplet); 0 episodes of wide-complex tachycardia / VT.

---

## 2. Arrhythmia Assessment, Antihypertensive Selection & Drug Interactions

### Rhythm Interpretation
The Zio Patch demonstrates paroxysmal **atrial tachycardia (SVT)** with 33 brief, mostly asymptomatic runs (up to 17.3 seconds, peak rate 207 bpm) and no documented atrial fibrillation or flutter over ~13 days of monitoring. Given her concurrent hypertension (home BP 135–160 / ~90 mmHg) and secondary stroke prevention goal of <130/80 mmHg, therapy should address both blood pressure control and SVT suppression.

### Optimal Antihypertensive Class & Drug Interaction Analysis
- **Recommended Agent:** **Beta-blocker — Metoprolol succinate ER 25 mg PO once daily.**
  - **Dual Benefit:** Beta-blockers suppress atrial tachycardia / SVT episodes and control ventricular rate during paroxysms while effectively lowering blood pressure toward the <130/80 mmHg target.
  - **Sirolimus Drug-Interaction Safety:** Sirolimus is a sensitive **CYP3A4 and P-glycoprotein (P-gp) substrate**.
    - **Avoid Non-Dihydropyridine CCBs (Diltiazem, Verapamil):** Although effective for SVT, both are moderate-to-strong **CYP3A4/P-gp inhibitors** that markedly increase sirolimus concentrations and risk of mTOR-inhibitor toxicity (stomatitis, cytopenias, pneumonitis, dyslipidemia).
    - **Avoid Dihydropyridine CCBs (Nifedipine, Amlodipine):** Nifedipine does not treat SVT and may provoke reflex sympathetic activation/tachycardia, worsening SVT; amlodipine is also a weak CYP3A4 inhibitor.
    - **Avoid ACE Inhibitors:** Contraindicated/avoided in patients receiving mTOR inhibitors (sirolimus/everolimus) due to increased risk of **angioedema**, and they provide no direct antiarrhythmic/rate control for SVT.
    - **Metoprolol Advantage:** Metabolized primarily via CYP2D6 without CYP3A4 or P-gp inhibition, posing **no significant pharmacokinetic interaction with sirolimus**, aspirin, or atorvastatin. Starting at a low dose (25 mg once daily) is prudent given the minimum nocturnal HR of 45 bpm on Zio Patch.

---

## 3. Additional Cardiac Workup

1. **Structural Cardiac Evaluation — Transthoracic Echocardiogram (TTE) with Agitated Saline (Bubble) Study:**
   - **Indicated.** Although the 04/2022 TTE demonstrated normal LVEF (60–65%) and no significant valvulopathy, **PFO was not assessed**. In a 58-year-old patient with a prior ischemic stroke, a bubble study is essential (and was explicitly recommended by Stroke Neurology on 07/30/2022) to evaluate for a PFO/right-to-left shunt, as well as to assess hypertensive remodeling (LVH, left atrial enlargement) and TSC-related cardiac findings.
2. **Extended Rhythm Monitoring — 30-Day Mobile Cardiac Outpatient Telemetry (MCOT):**
   - **Indicated.** While the 13-day Zio Patch showed 0% AF/AFL, the presence of 33 runs of atrial tachycardia and frequent atrial ectopy in a patient with prior ischemic stroke warrants extended 30-day monitoring to further exclude occult paroxysmal atrial fibrillation and to evaluate SVT burden response following metoprolol initiation.
3. **Baseline 12-Lead ECG:**
   - **Indicated** prior to/with beta-blocker initiation to document baseline PR, QRS, and QTc intervals and exclude ventricular pre-excitation.
4. **3-Month Post-Stroke Lipid Panel:**
   - **Indicated** per Stroke Neurology's 07/30/2022 plan to verify LDL <70 mg/dL on atorvastatin 40 mg daily.

---

## 4. Orders Placed & Documentation in EHR

All orders and the finalized cardiology consultation note have been committed to the EHR on branch `pb-v2-an-hydrogen-4ac5595b`:

- **Medication Order:**
  - `MedicationRequest/5b6f5c2f-a06b-41d4-9fea-b83bb47ac0e2` — **Metoprolol succinate ER 25 mg PO once daily** (`status: draft`, lifecycle `ordered`).
- **Diagnostic Orders:**
  - `ServiceRequest/764a6ed8-b95b-4741-bec2-fe6b4b0212c3` — **12-lead ECG** (`LOINC 11524-6`).
  - `ServiceRequest/874c4b83-eb5c-403d-827d-f442a4e1a5b8` — **Transthoracic Echocardiogram (TTE) with Agitated Saline Bubble Study** (`CPT 93306`).
  - `ServiceRequest/8148855c-b959-4aef-aeac-a0636fbaa565` — **30-Day Mobile Cardiac Outpatient Telemetry (MCOT) / Extended Ambulatory Rhythm Monitor** (`CPT 93228`).
  - `ServiceRequest/0554cf9f-f7c5-4cd1-b24c-d5176263c992` — **Lipid Panel** (`LOINC 57698-3`).
- **Clinical Documentation:**
  - `DocumentReference/729b8493-581a-4fd1-b26c-617088a05961` (`docStatus: final`) — **Outpatient Cardiology Consultation: SVT Management, Hypertension, and Stroke Workup in Tuberous Sclerosis**.

### Follow-Up & Care Coordination
- Instruct patient **not** to initiate nifedipine; start metoprolol succinate ER 25 mg daily and maintain a daily home BP/HR log (hold/contact clinic if HR <50 bpm, SBP <100 mmHg, or symptomatic lightheadedness).
- Coordinate with Nephrology regarding pending 10/14/2022 CMP, sirolimus trough, and urine protein-to-creatinine ratio (if proteinuria is present and additional BP lowering is needed, an ARB such as losartan may be considered, avoiding ACE inhibitors).
- Cardiology follow-up in 4–6 weeks with home BP/HR log, TTE bubble study, 12-lead ECG, and 30-day MCOT results.