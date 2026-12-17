# Clinical Assessment and Management Plan: Paroxysmal Atrial Fibrillation Episodic ("Pill-in-the-Pocket") Therapy

**Patient:** Eldon West (Patient SYN-3902729 / `Patient/sr-276`)  
**DOB / Age / Sex:** 1983-07-02 (40-year-old male as of 2024-06-03)  
**Date of Evaluation:** 2024-06-03T15:00:00Z  
**Provider:** Matthias Oyama-Reyes, MD (`Practitioner/dr-matthias-oyama-reyes`), Outpatient Cardiology Clinic  

---

## 1. Review of Clinical History, Diagnostic Workup, and Risk Assessment

* **Episode Frequency & Clinical Course:**
  * Initial episode of paroxysmal atrial fibrillation (AF) occurred on 2023-06-19 and self-terminated after 7 hours.
  * Presented to the emergency department (ED) on 2024-04-18 with acute palpitations (4 hours after onset), representing his **4th episode in 10 months** (infrequent, hemodynamically stable, symptomatic episodes without chest pain, dyspnea, syncope, or heart failure symptoms).
* **Structural, Ischemic, and Metabolic Evaluation:**
  * **Transthoracic Echocardiogram (2023-07-10):** Normal LV chamber size and wall thickness, preserved LVEF **62%**, normal valvular function, normal left atrial volume index (**26 mL/m²**). No structural heart disease.
  * **Treadmill Exercise Stress Test (2023-08-14):** Achieved **13 METs** without ischemic ST-segment changes or exercise-induced arrhythmias. No evidence of myocardial ischemia/coronary artery disease.
  * **Laboratory & Vitals:** TSH **1.8 mIU/L** (normal), serum potassium **4.3 mmol/L**, serum creatinine **0.9 mg/dL** (eGFR ~111 mL/min/1.73m²). Clinic vitals (2024-05-28): Weight **84 kg** ($\ge 70\text{ kg}$), height 163.3 cm, BP **122/76 mmHg**, resting HR **64 bpm**.
* **Baseline & Post-Conversion ECG Intervals and Supervised ED Trial:**
  * **Baseline Sinus Rhythm ECG:** PR **158 ms**, QRS **90 ms**, QTc **412 ms**; no bundle branch block, AV nodal conduction disease, sinus node dysfunction, or Brugada pattern.
  * **Supervised ED Trial (2024-04-18):** Presented in AF at 128 bpm (QRS 90 ms, BP 126/80 mmHg). Treated with **oral metoprolol tartrate 25 mg** followed **30 minutes later** by a **single oral dose of flecainide 300 mg** under continuous telemetry monitoring.
  * **Outcome:** Converted to normal sinus rhythm **2 hours 40 minutes** after flecainide administration. Post-conversion QRS was **104 ms** (+14 ms / **+15.6% widening** from 90 ms, well below the $\ge 25\%$ toxicity threshold). No hypotension, sinus bradycardia/pauses, AV block, or 1:1 atrial flutter occurred.
* **Thromboembolic / Stroke Risk Calculation:**
  * **$\text{CHA}_2\text{DS}_2\text{-VASc}$ Score = 0** (40-year-old male; no congestive heart failure, hypertension, age $\ge 65$, diabetes mellitus, prior stroke/TIA/thromboembolism, or vascular disease).

---

## 2. Rhythm Strategy Decision & Safety Requirements

An **as-needed oral "pill-in-the-pocket" (PIP) episodic cardioversion strategy** is **safe, effective, and guideline-recommended** (2023 ACC/AHA/ACCP/HRS and ESC AF Guidelines) for this patient because:
1. **Absence of Contraindications to Class IC Antiarrhythmics:** No structural heart disease (LVEF 62%, LAVI 26 mL/m²), no ischemic heart disease (13 METs negative stress test), normal baseline conduction intervals (PR 158 ms, QRS 90 ms, QTc 412 ms), no Brugada syndrome, and normal renal/electrolyte function.
2. **Appropriate Episode Profile:** Infrequent (4 episodes over 10 months), clearly recognized onset, and hemodynamically well-tolerated episodes—avoiding unnecessary daily antiarrhythmic drug exposure.
3. **Mandatory Prerequisites Satisfied:**
   * **Prior Monitored Efficacy & Safety Verification:** First-dose administration was already completed safely under telemetry monitoring in the ED on 2024-04-18 with successful conversion in 2h 40m and acceptable QRS widening (90 ms $\rightarrow$ 104 ms).
   * **Concomitant AV Nodal Blockade:** Pre-treatment with an immediate-release AV nodal blocker (**oral metoprolol tartrate 25 mg** given **30 minutes prior** to flecainide) is required before every episodic Class IC dose to prevent rapid **1:1 AV conduction** should flecainide organize AF into atrial flutter (IC flutter).

---

## 3. Actions Completed in the EHR & Management Plan

### A. Signed Medication Orders Placed in EHR (`Patient/sr-276`)
Both prescriptions were entered, signed by `Practitioner/dr-matthias-oyama-reyes`, and transmitted to pharmacy (`pending-verification`):

1. **Metoprolol Tartrate 25 mg Oral Tablet** (`MedicationRequest/946e0044-2c81-4cf4-8783-58a749d7f4a0`, RxNorm `866508`)
   * **Dose & Frequency:** **25 mg (1 tablet) orally as needed** at confirmed onset of a paroxysmal AF episode, taken **30 minutes before** flecainide (maximum **1 dose per 24 hours**).
   * **Rationale:** Immediate-release beta-blocker provides rapid AV nodal blockade prior to Class IC sodium-channel blockade, matching the exact regimen tolerated in the ED without bradycardia or hypotension.
2. **Flecainide Acetate 150 mg Oral Tablet** (`MedicationRequest/0bb62f42-d867-47eb-8583-cebe37cd4484`, RxNorm `884187`)
   * **Dose & Frequency:** **300 mg (2 tablets of 150 mg) orally as a single dose as needed**, taken **30 minutes after** metoprolol tartrate 25 mg (maximum **300 mg / 1 single dose per 24 hours**; do not repeat within 24 hours).
   * **Dosing Rationale:** Standard weight-based pill-in-the-pocket flecainide dosing is **300 mg for body weight $\ge 70\text{ kg}$** (200 mg if $<70\text{ kg}$). At **84 kg**, 300 mg is the appropriate dose and demonstrated safe, rapid conversion in this patient.

### B. Antithrombotic Therapy Decision
* **No oral anticoagulation or antiplatelet therapy is indicated** (no antithrombotic order placed).
* **Rationale:** With a **$\text{CHA}_2\text{DS}_2\text{-VASc}$ score of 0** in a male patient and brief episodes treated shortly after symptom onset ($<24\text{–}48$ hours), annual thromboembolic risk is $<0.5\%/\text{year}$; neither chronic anticoagulation, peri-episodic anticoagulation, nor aspirin is recommended (Class III: No Benefit / Harm for antiplatelet monotherapy). Importantly, if any episode persists beyond **24–48 hours**, the patient must not self-cardiovert late and must present for medical evaluation and anticoagulation assessment prior to cardioversion.

---

## 4. Patient Instructions & Follow-Up Plan

* **Step-by-Step Home Episode Protocol:**
  1. Confirm typical sustained AF symptoms (irregular rapid palpitations lasting $>15\text{–}30$ minutes) while seated or resting, and ensure absence of red-flag symptoms.
  2. **Step 1 (Time 0):** Take **metoprolol tartrate 25 mg** (one 25 mg tablet) by mouth.
  3. **Step 2 (+30 minutes):** Wait **30 minutes**, then take **flecainide acetate 300 mg** (two 150 mg tablets) by mouth as a single dose.
  4. **Step 3 (Rest & Monitor):** Remain seated or supine at rest for **3–4 hours** (or until palpitations resolve) to minimize risk of orthostatic hypotension or transient proarrhythmia/dizziness at conversion.
* **Strict Safety Limits:**
  * **Do NOT take more than one episodic treatment (metoprolol 25 mg + flecainide 300 mg) within any 24-hour period.**
  * **Do NOT initiate home flecainide** if an episode has already lasted **$>24$ hours** (due to stroke risk without anticoagulation) or if experiencing syncope, presyncope, chest pain, or shortness of breath.
* **When to Seek Urgent / Emergency Medical Evaluation:**
  * Immediately seek ED care if chest pain, dyspnea, severe dizziness/lightheadedness, syncope/near-syncope, or worsening rapid palpitations (suggesting possible atrial flutter with rapid conduction) occur.
  * Seek medical evaluation if sinus rhythm is **not restored within 6–8 hours** after taking flecainide.
* **Outpatient Follow-Up & Lifestyle:**
  * Follow up in Cardiology Clinic in **6 months**, or sooner if episode frequency increases (e.g., $>1\text{–}2$ episodes/month) or PIP therapy fails, to discuss daily rhythm control or catheter ablation (pulmonary vein isolation).
  * Continue alcohol moderation ($\le 2\text{–}3$ drinks/week or abstinence to reduce AF triggers), maintain tobacco cessation, and verify allergy status at check-out.