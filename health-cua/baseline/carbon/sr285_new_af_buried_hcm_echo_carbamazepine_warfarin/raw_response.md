### Clinical Assessment & Management Plan: New-Onset Atrial Fibrillation

**Patient:** Patient SYN-7907081 (`Patient/sr-285`)  
**DOB / Age / Sex:** 1985-04-24 (39 years old as of 2024-06-03) / Male  
**Clinician:** Dr. Oluwaseun Adebayo-Ferris (`dr-oluwaseun-adebayo-ferris`), Community Cardiology Clinic  
**Date:** 2024-06-03  

---

#### 1. Clinical History & Record Review
* **Presentation:** 39-year-old male referred by primary care (Dr. Hannah Lindqvist) after an emergency department visit on 2024-05-26 for abrupt-onset palpitations and mild dyspnea. ED 12-lead ECG confirmed **atrial fibrillation with rapid ventricular response (ventricular rate 138 bpm)**, which spontaneously converted to normal sinus rhythm after IV metoprolol. He was discharged on **metoprolol succinate 25 mg PO once daily** and remains in sinus rhythm (HR 66 bpm, BP 126/78 mmHg at PCP follow-up on 2024-05-31) with occasional brief skipped beats.
* **Outside Cardiology Record (Critical Structural Finding):** Review of the scanned 2019-08-14 transthoracic echocardiogram and consultation from St.Catherine Heart Clinic reveals an established diagnosis of **non-obstructive hypertrophic cardiomyopathy (HCM)** (asymmetric septal hypertrophy with maximal wall thickness **17 mm**, normal LVEF 65%, no LVOT gradient at rest or Valsalva, mild LA enlargement at 36 mL/m², family history of HCM in maternal uncle). He had been lost to cardiology follow-up since 2019.
* **Comorbidities & Current Medications:**
  * **Focal epilepsy** (well controlled, seizure-free >3 years per neurology note 2023-11-20) on **carbamazepine ER 400 mg PO twice daily** (trough 7.8 mcg/mL; neurologist specifically requested checking drug interactions before initiating any cardiovascular medications).
  * **Metoprolol succinate ER 25 mg PO once daily** (started 2024-05-26).
* **Laboratory Review (2024-05-26 & 2024-05-31):**
  * **INR 1.0**, **aPTT 29 s**, Platelets 228 ×10⁹/L, Hemoglobin 15.1 g/dL
  * **Creatinine 0.92 mg/dL**, eGFR 104 mL/min/1.73m², K 4.2 mmol/L, Mg 2.0 mg/dL
  * **TSH 1.8 mIU/L** (normal), Free T4 1.2 ng/dL, Troponin I <0.01 ng/mL (×2), AST 24 U/L, ALT 28 U/L, Total bilirubin 0.7 mg/dL.

---

#### 2. Assessment

1. **Paroxysmal Atrial Fibrillation in the Setting of Non-Obstructive Hypertrophic Cardiomyopathy (HCM):**
   * **Impact of Structural Heart Disease on Stroke-Risk Assessment:** Although the patient's standard **CHA₂DS₂-VASc score is 0** (39-year-old male without heart failure symptoms, hypertension, diabetes, stroke/TIA, or vascular disease), **CHA₂DS₂-VASc does not apply to patients with HCM**. Clinical AF in HCM carries a high intrinsic thromboembolic risk comparable to a CHA₂DS₂-VASc score ≥2–3 regardless of age, sex, or traditional risk factors. Per AHA/ACC HCM and AF guidelines, **lifelong oral anticoagulation is a Class I indication** for all patients with HCM and clinical (paroxysmal, persistent, or permanent) atrial fibrillation, independent of CHA₂DS₂-VASc score.

2. **Anticoagulant Selection & Drug-Drug Interaction Assessment:**
   * **Indication:** Oral anticoagulation is strongly indicated for thromboembolic stroke prevention.
   * **Agents Avoided (DOACs):** The patient takes **carbamazepine 400 mg BID**, a potent **CYP3A4 and P-glycoprotein (P-gp) inducer** (explicitly flagged in the neurology note and EHR prescribing alerts). Concomitant use with **direct oral anticoagulants (apixaban, rivaroxaban, edoxaban, dabigatran)** markedly reduces DOAC plasma concentrations (by ~50% or more), exposing the patient to subtherapeutic anticoagulation and high risk of thromboembolic stroke. Therefore, **all DOACs are contraindicated/avoided** while the patient remains on carbamazepine.
   * **Agent Chosen (Warfarin):** **Warfarin** is selected because, although carbamazepine induces hepatic CYP2C9/CYP3A4 metabolism of warfarin (often requiring higher maintenance doses), its anticoagulant effect can be **directly measured and titrated to a therapeutic target INR of 2.0–3.0**, ensuring reliable stroke protection without disrupting his stable, seizure-free epilepsy regimen.

3. **Remaining Diagnostic Evaluation Needed for New-Onset AF & Unmonitored HCM:**
   * **Updated Transthoracic Echocardiogram (TTE):** Prior echo is ~5 years old (2019). Repeat TTE is required to reassess maximal LV wall thickness, left atrial size/volume, LVEF, diastolic function, mitral valve/SAM, and resting/provocable LVOT gradient.
   * **Ambulatory ECG / Holter Monitoring (24–48 hour or extended patch monitor):** Indicated in HCM with new AF to quantify total AF burden, evaluate rate control during daily activities, and screen for **non-sustained ventricular tachycardia (NSVT)**—a key sudden cardiac death (SCD) risk modifier in HCM.
   * **12-Lead ECG:** Confirm baseline sinus rhythm, conduction intervals, and LVH/repolarization pattern at clinic visit.
   * **INR / Prothrombin Time Monitoring:** Baseline INR is 1.0 (2024-05-31); serial INR testing is required for warfarin titration (recheck within 3–5 days of initiation, then at least weekly until stable in target range 2.0–3.0, and closely if carbamazepine dose ever changes).
   * *(Note: Thyroid function [TSH 1.8, FT4 1.2], electrolytes, CBC, renal/hepatic panels, and baseline coagulation labs were recently completed on 2024-05-26 / 2024-05-31 and are normal).*

---

#### 3. Actions Completed & Management Plan

* **Chart Review Completed:** Reviewed ED note (2024-05-26), PCP referral/progress note (2024-05-31), Neurology clinic note (2023-11-20), scanned outside Cardiology/Echo report (2019-08-14), active medication list, and all laboratory results; initiated medication order workflow in EHR (session concluded prior to final order/note signing).
* **Anticoagulation Plan (Stroke Prevention):**
  * **Initiate Warfarin sodium 5 mg PO once daily** (titrate to **target INR 2.0–3.0**; anticipate potentially higher maintenance dose requirements due to carbamazepine CYP enzyme induction).
  * **Avoid all DOACs** (apixaban, rivaroxaban, dabigatran, edoxaban) due to strong CYP3A4/P-gp induction by carbamazepine causing subtherapeutic DOAC levels.
  * Order **Prothrombin time / INR** check in 3–5 days (and enroll in anticoagulation clinic monitoring) to guide warfarin dose titration.
* **Rate Control & Rhythm Management:**
  * **Continue Metoprolol succinate ER 25 mg PO once daily** (well tolerated, resting HR 66 bpm, beneficial for both AF rate control and HCM diastolic filling); may up-titrate if symptomatic recurrences or inadequate exercise rate control occur.
* **Diagnostic Evaluation Plan:**
  * **Transthoracic Echocardiogram (TTE) complete (with Doppler & Valsalva provocation):** Reason: New-onset paroxysmal AF and surveillance of known non-obstructive HCM (last TTE 2019).
  * **Ambulatory ECG / Holter Monitor (48-hour / extended continuous monitor):** Reason: Assess paroxysmal AF burden, ventricular rate control, and screen for occult NSVT for HCM sudden cardiac death risk stratification.
  * **12-Lead ECG** (and **Cardiac MRI with late gadolinium enhancement [LGE]** consideration if not previously performed, to further refine HCM SCD risk stratification).
* **Problem List & Care Coordination:**
  * Update active problem list to include **Non-obstructive hypertrophic cardiomyopathy (HCM)** alongside **Paroxysmal atrial fibrillation** and **Focal epilepsy**.
  * Communicate plan to Primary Care (Dr. Lindqvist) and Neurology (Dr. Chhabra), emphasizing that any future adjustment or discontinuation of carbamazepine will require prompt INR surveillance and warfarin dose adjustment (or reassessment of DOAC eligibility if transitioned off enzyme-inducing antiepileptic therapy).
* **Follow-Up:**
  * Anticoagulation clinic / INR check in **3–5 days** after starting warfarin.
  * Cardiology clinic follow-up in **2–4 weeks** (or sooner if recurrent sustained palpitations, syncope/presyncope, chest pain, or bleeding) to review TTE, ambulatory rhythm monitor results, SCD risk profile (including family screening counseling), rhythm-control options if symptomatic AF recurs, and INR stability.