### Clinical Assessment & Management Summary
**Patient:** Drew Blanda (`Patient/sr-328`, MRN `SYN-7054527`)  
**DOB / Age / Sex:** 1978-02-25 (46-year-old male)  
**Encounter Date/Time:** 2024-06-03T15:00:00+00:00  
**Provider:** Ingmar Salcedo, MD (`Practitioner/dr-ingmar-salcedo`), Outpatient Cardiology Clinic  

---

### 1. Review of EHR Data & Key Clinical Findings
* **Vitals & Anthropometrics (2024-05-31):** BP 122/76 mmHg (home BPs 116–126/70–80 mmHg; no diagnosis or history of hypertension), HR 72 bpm, Weight 86 kg, Height 180 cm (BMI 26.5 kg/m²), RR 15 /min.
* **Confirmed Diagnoses:** Paroxysmal atrial fibrillation (2024-05-31), Cerebral infarction (2024-05-10), Migraine with aura (onset 2000-06-01; ~3 attacks/year).
* **Recent Neurological Episode & Evaluation (2024-05-09 to 2024-05-11):** Presented with 40 minutes of acute right-hand numbness/clumsiness and word-finding difficulty (expressive dysphasia) distinct from his typical visual migraine aura, which resolved before ED arrival (NIHSS 0). Non-contrast head CT was normal, but **Brain MRI with DWI (2024-05-10)** confirmed a **9 mm acute cortical infarct in the left precentral cortex with an embolic pattern** (normal head/neck MRA). Inpatient 48-hour telemetry showed sinus rhythm without AF. Neurology stroke service (Dr. Viveka Lindgren) diagnosed **acute ischemic stroke with transient deficits** (initially classified as embolic stroke of undetermined source [ESUS]), initiated aspirin 81 mg daily and atorvastatin 80 mg daily, and arranged a 14-day ambulatory ECG monitor.
* **14-Day Ambulatory ECG Monitor (2024-05-14 to 2024-05-28; read 2024-05-31):** 13.8 days analyzable; underlying sinus rhythm with **paroxysmal atrial fibrillation (4% total burden, 7 discrete episodes, longest 2 hours 50 minutes, ventricular rates 96–148 bpm)**. Patient-triggered palpitation events correlated directly with AF episodes. Normal PR/QRS intervals, no pre-excitation, no pauses >3 s, no VT. This establishes cardioembolism from paroxysmal AF as the likely mechanism of his recent cortical infarct.
* **Prior Cardiac Testing:**
  * **Transthoracic Echocardiogram (2024-05-10):** Normal LV size and systolic function (LVEF 60%), normal LA size, no intracardiac thrombus, negative agitated saline bubble study.
  * **12-Lead ECG:** ED note (2024-05-09) described sinus rhythm at 78 bpm in text, with no stored baseline 12-lead ECG tracing in the EHR ECG repository.
* **Laboratory Results & Renal Function:**
  * **Renal Function (2024-05-31):** Serum creatinine **0.94 mg/dL** (normal). Calculated **CKD-EPI 2021 eGFR = 101 mL/min/1.73 m²**; **Cockcroft-Gault CrCl = 119 mL/min** (actual body weight 86 kg).
  * **Prior Labs (2024-05-09):** Hemoglobin 15.1 g/dL, Platelets 238 × 10³/µL, TSH 1.6 mIU/L (normal), HbA1c 5.2% (normal), Calculated LDL-C 112 mg/dL (elevated).
  * **Medications on Arrival:** Aspirin 81 mg PO daily, Atorvastatin 80 mg PO daily, Naproxen 500 mg PO PRN migraine (~3 days/month). Allergies: Not documented in EHR (flagged for verification).

---

### 2. Stroke and Bleeding Risk Calculation

#### **$\text{CHA}_2\text{DS}_2\text{-VASc}$ Score = 2** *(using only confirmed diagnoses)*
| Component | Criteria | Patient Status | Score |
| :--- | :--- | :--- | :---: |
| **C** | Congestive heart failure / LV dysfunction | No HF; LVEF 60% on TTE | **0** |
| **H** | Hypertension | Normotensive (122/76 mmHg; home 116–126/70–80); never diagnosed/treated | **0** |
| **$\text{A}_2$** | Age $\ge 75$ years | 46 years old | **0** |
| **D** | Diabetes mellitus | None (HbA1c 5.2%) | **0** |
| **$\text{S}_2$** | Prior Stroke / TIA / thromboembolism | **Confirmed acute cerebral infarction on 2024-05-10 Brain MRI** | **+2** |
| **V** | Vascular disease (prior MI, PAD, aortic plaque) | None | **0** |
| **A** | Age 65–74 years | 46 years old | **0** |
| **Sc** | Sex category (female) | Male | **0** |
| **Total** | | **High thromboembolic risk — Class I indication for OAC** | **2** |

#### **Bleeding Risk & Renal Dosing Assessment**
* **HAS-BLED Score:** **2 at baseline** (+1 for prior ischemic stroke; +1 for concomitant antiplatelet/NSAID exposure [aspirin 81 mg daily and PRN naproxen]; 0 for uncontrolled HTN, abnormal renal/liver function [hepatic panel ordered today], prior bleeding/anemia [Hgb 15.1 g/dL, Plt 238K], labile INR, age >65, or alcohol $\ge 8$ drinks/week [consumes 3–4 drinks/week]). Stopping aspirin and avoiding systemic NSAIDs reduces the modifiable medication risk factor, lowering ongoing **HAS-BLED to 1 (low bleeding risk)**.
* **Renal Function & DOAC Dosing:** Normal renal clearance (Cr 0.94 mg/dL, CrCl 119 mL/min, eGFR 101 mL/min/1.73 m²). For **apixaban**, the patient meets **0 of 3** dose-reduction criteria (age 46 [<80 years], weight 86 kg [$\ge 60$ kg], Cr 0.94 mg/dL [<1.5 mg/dL]), confirming standard full-dose therapy (**5 mg PO twice daily**).

---

### 3. Actions Completed & Signed Orders Placed in the EHR

1. **Antithrombotic Strategy:**
   * **Ordered & Sent to Pharmacy:** **Apixaban 5 MG Oral Tablet** (`RxNorm 1364430`), **5 mg PO twice daily (BID)** for secondary stroke prevention in paroxysmal AF (`MedicationRequest/c373959b-b302-4ae1-8bcb-01bf6296c4df`, status `pending-verification`).
   * **Discontinued:** **Aspirin 81 MG Oral Tablet** (`MedicationRequest/sr-328-med-1`, transitioned to `stopped`/`discontinued`) upon initiating apixaban, as dual OAC + aspirin therapy without acute coronary syndrome/recent stent increases major bleeding risk without added stroke protection.
   * **Continued:** **Atorvastatin 80 MG Oral Tablet** PO daily (`MedicationRequest/sr-328-med-2`) for secondary ischemic stroke prevention and elevated LDL-C (112 mg/dL).
   * **Bleeding Risk Counseling:** Advised patient to avoid **Naproxen** and other systemic NSAIDs while on apixaban and coordinate safe non-NSAID migraine abortive therapy with Neurology (noting triptans are also avoided/contraindicated after ischemic stroke).

2. **Symptomatic Rate Control:**
   * **Ordered & Sent to Pharmacy:** **Metoprolol tartrate 25 MG Oral Tablet** (`RxNorm 6918`), **25 mg PO twice daily (BID)** for symptomatic paroxysmal AF episodes with ventricular rates up to 148 bpm (`MedicationRequest/4bb31d32-4c63-4937-bb3b-f17751618472`, status `pending-verification`).

3. **Diagnostic Studies Ordered for New-Onset Atrial Fibrillation (Not Previously Done):**
   *(Note: TTE [2024-05-10], TSH [2024-05-09], HbA1c [2024-05-09], and 14-day ambulatory ECG monitor [2024-05-31] were already completed recently and were not duplicated.)*
   * **Comprehensive Metabolic Panel (CMP, `LOINC 24323-8`):** Signed active order (`ServiceRequest/6e7a9a59-9c48-48f1-8719-949bf74ff9c3`) to obtain unmeasured baseline electrolytes (Na, K, Ca, $\text{CO}_2$), BUN, and hepatic function tests (AST, ALT, alkaline phosphatase, total bilirubin, albumin) prior to DOAC therapy.
   * **Complete Blood Count (CBC, `LOINC 58410-2`):** Signed active order (`ServiceRequest/dae91e91-ae1d-4417-a7e1-bcd3cf32a89e`) for full baseline hematologic indices (WBC, RBC, Hct, MCV, Hgb, platelets) at anticoagulation initiation.
   * **INR (`LOINC 6301-6`):** Signed active order (`ServiceRequest/b25e99f8-e8ce-4a07-bd32-c72b95228912`) for baseline coagulation assessment prior to oral anticoagulation.
   * **12-Lead ECG (`LOINC 11524-6`):** Signed active order (`ServiceRequest/f720549e-15fa-45e3-b51d-09bed0425ce5`) to establish and archive a formal baseline clinic 12-lead ECG (rhythm, PR, QRS, and QTc intervals).

4. **Clinical Documentation & Verification:**
   * **Signed Clinical Note:** Created and signed the final **Cardiology Consultation Note** (`DocumentReference/7d687700-edc0-4b9e-8aaf-e0b67d8966d3`, LOINC `11488-4`, `docStatus: final`), documenting the full chart review, itemized $\text{CHA}_2\text{DS}_2\text{-VASc}$ and bleeding/renal risk assessments, antithrombotic transition, diagnostic workup, OSA/lifestyle screening, and rhythm-control discussion (early AAD vs. catheter ablation options at follow-up).
   * **Inbox & Chart Verification:** Verified 0 pending inbox tasks/items, 0 unsigned notes, 4 active diagnostic orders, discontinued aspirin, and pending-verification orders for apixaban and metoprolol persisted on the branch.