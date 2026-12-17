### Clinical Assessment

**Patient:** 41-year-old male (DOB: 1985-04-24, MRN: SYN-7907081)  
**Encounter:** Outpatient Cardiology Follow-up (New Paroxysmal Atrial Fibrillation)  

#### 1. Clinical History & Key Findings
- **Recent Presentation:** Presented to the ED on 2024-05-26 with new-onset paroxysmal atrial fibrillation (AF); evaluated by PCP on 2024-05-31 and referred to cardiology.
- **Structural Heart Disease (Outside Record, 2019-08-14):** Echocardiogram demonstrated **Hypertrophic Cardiomyopathy (HCM)** with prominent asymmetric septal hypertrophy (IVS 22 mm, PW 10 mm, LVEF 70%), resting LVOT gradient 16 mmHg increasing to 58 mmHg with Valsalva, systolic anterior motion (SAM) of the mitral valve with mild mitral regurgitation, and left atrial dilation (42 mm). He has had no cardiology follow-up since moving in 2020.
- **Physical Exam (PCP, 2024-05-31):** Systolic murmur at the left sternal border that increases on standing, consistent with dynamic LVOT obstruction from HCM.
- **Family History:** Father died suddenly at age 47 ("heart problem"), raising concern for sudden cardiac death (SCD) risk in HCM.
- **Current Medications:**
  - **Metoprolol succinate 25 mg ER daily** (started for AF rate control; also beneficial for HCM LVOT obstruction)
  - **Carbamazepine 400 mg ER** (for focal epilepsy; stable, level 8.4 µg/mL on 2023-11-20)
- **Laboratory Results (2024-05-26):** Cr 0.9 mg/dL, eGFR 108 mL/min/1.73m², K 4.1 mEq/L, Hgb 15.1 g/dL, Plt 241 × 10³/µL, INR 1.0, ALT 26 U/L. Thyroid function tests have never been checked.

---

### 2. Stroke-Risk Assessment & Anticoagulation Decision
- **Impact of Structural Heart Disease:** Although the patient's CHA₂DS₂-VASc score is 0 (age 41, male, no hypertension, diabetes, stroke, or vascular disease), **atrial fibrillation in the setting of hypertrophic cardiomyopathy carries a high thromboembolic stroke risk**. Per ACC/AHA/ESC guidelines, **oral anticoagulation is strongly indicated** for all patients with HCM and clinical AF, **independent of the CHA₂DS₂-VASc score**.
- **Agent Selection & Drug-Drug Interaction:**
  - **Chosen Agent:** **Warfarin** (target INR 2.0–3.0).
  - **Agents Avoided:** **Direct oral anticoagulants (DOACs)**—apixaban, rivaroxaban, edoxaban, and dabigatran—must be **avoided** because the patient takes **carbamazepine**, a **strong CYP3A4 and P-glycoprotein (P-gp) inducer** that markedly reduces DOAC plasma concentrations, risking subtherapeutic anticoagulation and stroke.
  - *Note:* Carbamazepine can also induce warfarin metabolism, so close INR monitoring is required during initiation and dose titration.

---

### 3. Management Plan & Remaining Evaluation
1. **Stroke Prevention:**
   - Initiate **Warfarin** (e.g., 5 mg PO daily) with target **INR 2.0–3.0** and close INR monitoring.
2. **Diagnostic Studies Needed:**
   - **Thyroid Function Tests (TSH, Free T4):** Baseline evaluation for reversible/secondary causes of new-onset AF (never previously checked).
   - **Transthoracic Echocardiogram (TTE):** Updated assessment of LV wall thickness, LVOT gradient (resting and Valsalva), LA size, LVEF, and mitral regurgitation (last echo was 5 years ago in 2019).
   - **Ambulatory ECG Monitoring (Holter / Zio patch):** To assess AF burden, rate control on metoprolol succinate, and screen for nonsustained ventricular tachycardia (NSVT) for HCM sudden cardiac death risk stratification.
3. **Rate/Rhythm & HCM Management:**
   - Continue **Metoprolol succinate 25 mg ER daily** (titrate as needed for rate control and LVOT gradient reduction).
   - Avoid vasodilators/diuretics that could worsen LVOT obstruction.
   - Follow up in cardiology clinic with TTE, ambulatory ECG, thyroid labs, and INR results to complete HCM SCD risk stratification (given family history of premature SCD).

---

### Actions Completed in the EHR
- Reviewed all patient notes (ED note 2024-05-26, PCP note 2024-05-31, Neurology/PCP note 2023-11-20, and Outside Cardiology/Echo record 2019-08-14), medications, and laboratory results.
- Opened the **Orders** module and **Prescribe medication** dialog for Patient `SYN-7907081` (`Patient/sr-285`), and entered the TSH order reason (`New-onset atrial fibrillation; baseline thyroid evaluation`) prior to session completion. *(Note: Orders and the clinical note were not yet signed/submitted before session end and should be finalized in the EHR.)*