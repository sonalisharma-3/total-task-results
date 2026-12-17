# Clinical Assessment and Management Plan: Immunosuppression Management After COVID-19 Infection

- **Patient:** MRN4274958945 (56-year-old female; DOB: 1965-08-15)
- **Date/Time of Assessment:** 2022-02-02T23:17:00+00:00
- **Author:** Dr. Robert Kim, MD — Internal Medicine Outpatient Clinic (`dr-robert-kim`)
- **EHR Documentation:** Signed Progress Note filed and finalized as `DocumentReference/d6102de6-6971-4115-95cc-4b0d3792fb6f` on branch `pb-v2-an-neon-fd005602`.

---

## 1. Review of Clinical Status

### Current Immunosuppressive Medications and Indications
1. **Mycophenolate mofetil (CellCept) — 1000 mg PO twice daily** (two 500 mg tablets BID; ongoing for ~2 years since April 2020; most recent active order `MedicationRequest/149515` on 2022-01-11)
   - **Indication:** Sight-threatening ocular inflammatory disease — **anterior uveitis / unspecified iridocyclitis** (`H20.9`), **bilateral retinal vasculitis** (`H35.063`), and **cystoid macular edema of the right eye** (`H35.351`), managed by **Ophthalmology** (most recent ocular imaging/fluorescein angiography on 2022-01-06).
   - **Current Status:** **Temporarily held.** Initial guidance to hold MMF was given on 2022-01-18 following close COVID-19 exposure (`DocumentReference/155854`, `155855`), and subsequent notes (2022-01-29, 2022-01-31, 2022-02-01) confirm MMF has remained withheld since COVID-19 diagnosis. *(Note: Minor date discrepancies exist in prior chart notes—e.g., "12/28" in the 01/24 note and "01/19/2025" in the 01/29 note—likely reflecting transcription/date-shift artifacts, though all notes consistently confirm MMF is currently held.)*
2. **Prednisone — 5 mg PO once daily** (chronic systemic corticosteroid therapy for ~2 years since April 2020; ordered 2020-04-15, 2021-01-26, 2021-08-13, 2021-10-18; documented as ongoing on 2022-01-04, 2022-01-18, 2022-01-24, and 2022-02-01)
   - **Indication:** Ocular inflammatory disease (anterior uveitis / retinal vasculitis / CME).
   - **Current Status:** **Continued without interruption.**

### COVID-19 Infection Timeline, Vaccination, and Current Symptom Status
- **2022-01-16:** Received **Moderna COVID-19 mRNA booster** (50 mcg / 0.25 mL IM; `MedicationRequest/149512`, `Procedure/148321`).
- **2022-01-18:** Video visit following **close contact exposure** to former spouse (who tested positive on 2022-01-17). Patient noted mild rhinorrhea and generalized aches for a few days (initially suspected to be post-vaccine). Advised to hold MMF, contact Ophthalmology, and undergo SARS-CoV-2 testing on 2022-01-22 (`DocumentReference/155854`, `155855`).
- **2022-01-22 – 2022-01-23:** **SARS-CoV-2 RT-PCR (nasal swab)** collected 2022-01-22 (`Procedure/148319`) and resulted **Detected** on 2022-01-23T06:26:00 (`Observation/152812`).
- **2022-01-24:** Telemedicine evaluation for confirmed COVID-19 (`DocumentReference/155853`). Reported nasal congestion/rhinorrhea and mild, questionable chest tightness; **no fever, no sore throat, no dyspnea/tachypnea**, well-appearing and speaking in full sentences.
- **2022-01-29 & 2022-01-31:** Telephone follow-ups (`DocumentReference/155852`, `155851`) documented an overall mild, stable clinical course, but **persistent nasal congestion**. On 2022-01-31, Ophthalmology recommended postponing MMF reinitiation, and an Infectious Disease (ID) e-consult was requested.
- **2022-02-01:** ID e-consult completed (`DocumentReference/155850`).
- **2022-02-02 (Current):** Overall **mild, afebrile, non-hypoxemic course** without hospitalization; however, the most recent clinical documentation (2022-01-31) indicates **persistent mild nasal congestion** (incomplete symptom resolution).

### Monoclonal Antibody (mAb) Therapy Eligibility and Reason for Non-Qualification
- **Eligibility Risk Profile:** The patient had multiple high-risk factors for progression to severe COVID-19 (pharmacologic immunosuppression with MMF and chronic prednisone, obesity [BMI 34], chronic diastolic heart failure, hypertension, and recent major cardiothoracic surgery/VF arrest).
- **Why She Did Not Qualify:** Per the 2022-01-24 telemedicine note (`DocumentReference/155853`) and 2022-02-01 ID e-consult (`DocumentReference/155850`), **no request for monoclonal antibody therapy was pursued initially**. When an application was subsequently submitted, it was **promptly declined for being outside the eligible treatment window** (EUA required administration within **7–10 days of symptom onset**, and her symptom onset was difficult to pinpoint due to mild upper respiratory symptoms overlapping with her recent Moderna booster).

### Relevant Comorbidities Affecting Risk Assessment
- **High-Risk Cardiovascular History:**
  - **Thoracic / ascending aortic aneurysm** (`I71.2`, `I71.21`), status post ascending aortic interposition graft with hemiarch replacement under deep hypothermic circulatory arrest (October 2021).
  - **Postoperative ventricular fibrillation (VF) cardiac arrest** (`Z86.74`) within 24 hours of surgery during PA catheter removal (Electrophysiology assessed low recurrence risk given preserved LVEF and non-obstructive CAD; amiodarone discontinued).
  - **Chronic diastolic congestive heart failure (HFpEF)** (`I50.32`; NT-proBNP 198 pg/mL on 2022-01-04).
  - **Arrhythmias:** Supraventricular tachycardia (`I47.1`) and nonsustained ventricular tachycardia (`I47.29`).
  - **Suboptimally controlled essential hypertension** (`I10`; BP 146/80 mmHg on 2022-01-07; on HCTZ 25 mg, spironolactone 50 mg, amlodipine 10 mg).
  - **Coronary artery calcification / mild non-obstructive CAD** (`I25.10`, `I25.84`), **hyperlipidemia** (`E78.5`; LDL 147 mg/dL on simvastatin 20 mg), **nonrheumatic mitral and aortic insufficiency** (`I34.0`, `I35.1`), **left subclavian/carotid artery disease**.
- **Metabolic, Renal, and Other Comorbidities:**
  - **Obesity:** Weight 100.2 kg (221 lb), **BMI 34 kg/m²** (2022-01-07).
  - **Prediabetes** (`R73.03`; HbA1c 5.4% on 2022-01-04).
  - **Recurrent nephrolithiasis** (`N20.0`; recent CT abdomen/pelvis 2022-02-01), hypercalciuria, hyperoxaluria, secondary hyperparathyroidism; **unspecified CKD** (`N18.9`), with preserved baseline renal function (Cr 0.92 mg/dL, eGFR 70 mL/min/1.73 m² on 2022-01-04).
  - **Vitamin D deficiency** (25-OH Vitamin D 15.21 ng/mL on 2022-01-18) and **NASH** (`K75.81`; normal AST 18.43 U/L and ALT 26.46 U/L on 2022-01-04).
  - **Immunocompromised status (CMS-HCC)** (`D84.9`).
  - **Allergies (per 2022-01-06 clinic note; no structured FHIR allergy record on file):** Beta-adrenergic blockers (swelling/edema), atorvastatin (chest tightness), meperidine (nausea/vomiting), omeprazole (tongue swelling), ipecac (nausea/vomiting).

---

## 2. Evaluation of Factors Affecting Immunosuppressant Management

1. **Duration Since COVID-19 Diagnosis:**
   - As of **2022-02-02**, the patient is **11 days** from positive SARS-CoV-2 PCR collection (2022-01-22), **10 days** from result (2022-01-23), and **9 days** from formal clinical evaluation (2022-01-24).
   - This places her within—but not yet at the end of—the standard **1–2 week (7–14 day)** holding period recommended for symptomatic COVID-19 in patients on antimetabolite therapy.
2. **Current Symptom Status:**
   - Although her illness has remained mild and afebrile without lower respiratory tract involvement, the most recent clinical contact (**2022-01-31**) documented **ongoing nasal congestion**. Because symptoms have not yet demonstrated clear resolution, immediate unverified resumption of MMF is premature.
3. **Adrenal Insufficiency Risk with Chronic Steroid Use:**
   - The patient has been on **prednisone 5 mg PO daily for ~2 years**, placing her at risk for **hypothalamic-pituitary-adrenal (HPA) axis suppression** and secondary adrenal insufficiency.
   - Abrupt discontinuation of prednisone during acute viral infection risks **adrenal crisis**, and any clinical deterioration or acute physiologic stress may warrant temporary **stress-dose corticosteroid supplementation**.
4. **Specialist Coordination:**
   - **Ophthalmology** (her prescribing uveitis/retina specialist) is the essential specialist for coordination. Because the patient has **anterior uveitis, bilateral retinal vasculitis, and right cystoid macular edema**, prolonged interruption of MMF carries a meaningful risk of **sight-threatening ocular inflammation flare**. All decisions regarding holding versus resuming MMF must be jointly aligned with Ophthalmology.

---

## 3. Management Recommendations and Supporting Rationale

### A. Mycophenolate Mofetil (CellCept 1000 mg PO BID) — Timing of Resumption
- **Recommendation:** **Continue holding MMF temporarily** until there is **clear clinical improvement / resolution of active COVID-19 symptoms** (resolution or clear improvement of residual nasal congestion) and completion of the **1–2 week (7–14 day) holding period** from diagnosis (Day 14 from 01/22–01/24 falls around **2022-02-05 to 2022-02-07**).
- **Action Steps:**
  1. Reassess the patient's symptom status promptly (today, 2022-02-02) and again around **2022-02-05 to 2022-02-07** (Day 14 post-diagnosis).
  2. If nasal congestion has resolved or clearly improved and she remains afebrile without new or worsening symptoms, **resume mycophenolate mofetil 1000 mg PO BID around 2022-02-05 to 2022-02-07**, **strictly in coordination with Ophthalmology**.
- **Rationale:** Consistent with the 2022-02-01 ID e-consult (`DocumentReference/155850`) and clinical guidance for symptomatic COVID-19 in immunosuppressed patients, holding non-essential antimetabolite therapy (MMF) for 1–2 weeks or until clear clinical improvement minimizes the risk of prolonged viral replication or clinical progression in a high-risk host, while targeting resumption once symptoms improve avoids an unnecessarily long hiatus that could precipitate sight-threatening uveitis or retinal vasculitis flare.

### B. Corticosteroid Management (Prednisone 5 mg PO Daily)
- **Recommendation:** **Maintain prednisone 5 mg PO daily without interruption.** Do **NOT** abruptly hold or discontinue prednisone.
- **Rationale:**
  1. Prevents **adrenal crisis** secondary to HPA-axis suppression from ~2 years of chronic systemic corticosteroid therapy.
  2. Provides baseline anti-inflammatory protection against ocular flare while MMF is temporarily held.
- **Stress-Dose Consideration:** Counsel the patient on signs/symptoms of adrenal insufficiency (severe fatigue, orthostatic lightheadedness/dizziness, nausea/vomiting, abdominal pain, hypotension). If she develops fever, clinical worsening of COVID-19, or significant physiologic stress, **temporarily increase corticosteroid dosing (stress-dose steroids)** in consultation with Internal Medicine / Endocrinology / Ophthalmology.

### C. Specialist Coordination
- **Ophthalmology (Primary Prescriber — Uveitis/Retina Specialist):**
  - Directly communicate the 2022-02-01 ID e-consult recommendations and current symptom timeline to align on the exact MMF restart date (target ~2022-02-05 to 2022-02-07 pending symptom improvement).
  - Reinforce **ocular flare precautions**: instruct the patient to seek **urgent Ophthalmology evaluation** if she experiences eye pain, redness, photophobia, blurred/decreased vision, or new floaters while MMF is held.
- **Infectious Disease:**
  - Re-engage ID if COVID-19 symptoms fail to improve beyond 14 days, worsen, or rebound.
- **Cardiology / Primary Care:**
  - Maintain close outpatient monitoring of blood pressure and cardiopulmonary status given her high-risk cardiovascular history (s/p ascending aortic aneurysm repair, prior postoperative VF arrest, HFpEF, SVT/NSVT, suboptimally controlled HTN).

---

## 4. Contingency Guidance if Symptoms Persist or Worsen

1. **If Mild Symptoms (Nasal Congestion) Persist Beyond 14 Days (Past ~2022-02-05 to 2022-02-07):**
   - Perform a structured clinical reassessment (telemedicine or in-person visit) to differentiate persistent active SARS-CoV-2 infection from post-viral rhinitis, allergic rhinitis, or secondary bacterial sinusitis.
   - Coordinate jointly with **Ophthalmology and Infectious Disease** on whether to extend the MMF hold briefly or cautiously resume MMF despite mild, afebrile, non-progressive upper airway congestion to protect against sight-threatening ocular flare.
   - Consider rapid antigen testing if assessing ongoing active infectivity (noting that RT-PCR can remain positive for weeks due to non-viable viral RNA and should not be used alone to delay necessary immunosuppression indefinitely).
2. **If Symptoms Worsen or Red Flags Develop** (new/recurrent fever, shortness of breath, hypoxia, chest pain/tightness, palpitations, syncope, severe fatigue, orthostasis/hypotension):
   - **Continue holding MMF.**
   - Direct the patient to seek **immediate Emergency Department evaluation** given her immunocompromised state and complex cardiovascular history.
   - Evaluate promptly for **stress-dose corticosteroids** (adrenal insufficiency), COVID-19 progression (e.g., hypoxemia requiring inpatient therapy such as remdesivir/dexamethasone), or acute cardiopulmonary decompensation.
3. **If Ocular Symptoms Develop While MMF Is Held** (eye pain, redness, photophobia, blurred/decreased vision, new floaters):
   - Arrange **urgent Ophthalmology evaluation** for localized (topical/periocular) or temporary systemic corticosteroid adjustment rather than uncoordinated restart of MMF during active symptomatic infection.