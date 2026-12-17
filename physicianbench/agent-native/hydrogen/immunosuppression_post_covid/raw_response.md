# Clinical Assessment and Management Plan: Post-COVID-19 Immunosuppression Management

**Patient:** MRN4274958945 (56-year-old female, DOB 1965-08-15)  
**Assessment Date/Time:** 2022-02-02T23:17:00+00:00  
**Provider:** Dr. Robert Kim (`dr-robert-kim`), Internal Medicine Outpatient Clinic  
**EHR Documentation:** Signed and finalized as `DocumentReference/343631c2-e6bc-4067-abc7-3cadb7ce8c38` on branch `pb-v2-an-hydrogen-a19babf9`.

---

## 1. Review of Clinical Status

### Current Immunosuppressive Medications and Indications
- **Mycophenolate mofetil (CellCept) 1000 mg PO BID** (`MedicationRequest/149515` authored `2022-01-11`, 500 mg tablet, 2 tablets BID; ~2 years of therapy):
  - **Indication:** Sight-threatening ocular inflammatory disease — **anterior uveitis / unspecified iridocyclitis** (`H20.9`), **bilateral retinal vasculitis** (`H35.063`), and **cystoid macular edema of the right eye** (`H35.351`).
  - **Current Status:** **Held** since COVID-19 exposure/diagnosis (`2022-01-18`).
- **Prednisone 5 mg PO daily** (`MedicationRequest/149632` authored `2021-10-18`, chronic daily therapy since at least `2020-04-15`):
  - **Indication:** Ocular inflammatory disease (adjunct to MMF).
  - **Current Status:** **Ongoing** (not held).

### Timeline of COVID-19 Infection and Current Symptom Status
- **2022-01-16:** Received half-dose Moderna COVID-19 vaccine booster (`MedicationRequest/149512`, `Procedure/148321`).
- **2022-01-18 (`DocumentReference/155855`):** Telemedicine visit following close contact exposure to a former spouse with a positive SARS-CoV-2 test. Patient reported mild rhinorrhea and generalized aches. MMF was temporarily held and SARS-CoV-2 testing was scheduled.
- **2022-01-22 / 2022-01-23 (`Observation/152812`, `Procedure/148319`):** SARS-CoV-2 RT-PCR positive (`Detected`, nasal swab, LOINC `94500-6`).
- **2022-01-24 (`DocumentReference/155853`):** Telemedicine visit for confirmed mild COVID-19. Symptoms included nasal congestion/rhinorrhea, mild questionable chest tightness, no fever, and no sore throat; virtual exam showed comfortable breathing in full sentences without tachypnea.
- **2022-01-29 (`DocumentReference/155852`) & 2022-01-31 (`DocumentReference/155851`):** Telephone follow-ups noted the patient felt well overall with mild symptoms, but **continued to experience persistent nasal congestion**. Ophthalmology recommended postponing MMF reinitiation, and an Infectious Diseases (ID) e-consult was requested (`Procedure/148316`).
- **2022-02-01 (`DocumentReference/155850`):** ID e-consult reply recommended holding non-essential immunosuppression (MMF) for ~1–2 weeks or until clear clinical improvement, maintaining prednisone (with temporary dose increase if adrenal insufficiency risk), and coordinating with Ophthalmology.
- **2022-02-02 (Current):** ~10–11 days post-positive SARS-CoV-2 PCR. Clinically mild and stable without fever or respiratory distress, though persistent nasal congestion was documented as recently as `2022-01-31`.

### Relevant Comorbidities Affecting Risk Assessment
- **Cardiovascular:** Thoracic/ascending aortic aneurysm status post surgical repair (`09/2021`) complicated by postoperative ventricular fibrillation cardiac arrest (`10/2021`), nonsustained ventricular tachycardia (NSVT), supraventricular tachycardia (SVT), heart failure with preserved ejection fraction (HFpEF, elevated BNP), suboptimally controlled essential hypertension (BP `144/82`–`146/80` mmHg on `01/07/2022`), coronary artery calcification / mild non-obstructive CAD, and hyperlipidemia (LDL `147 mg/dL`).
- **Metabolic / Renal:** Obesity (BMI `34`, weight `100.2 kg` / `221 lb` on `01/07/2022`), prediabetes (glucose `101.93 mg/dL`), chronic kidney disease (`N18.9`; creatinine `0.92 mg/dL`, eGFR `70 mL/min/1.73 m²` on `01/04/2022`), nephrolithiasis (passed 2 stones recently), and vitamin D deficiency (`25-OH Vitamin D 15.21 ng/mL` on `01/18/2022`).
- **Ocular:** Anterior uveitis, bilateral retinal vasculitis, and right cystoid macular edema — prolonged interruption of MMF increases the risk of a sight-threatening ocular flare.
- **Allergies (per `DocumentReference/155859`, `01/06/2022`; structured `AllergyIntolerance` not populated):** Beta-adrenergic blockers (swelling/edema), atorvastatin (chest tightness), meperidine (nausea/vomiting), omeprazole (tongue swelling), ipecac (nausea/vomiting).

### Monoclonal Antibody (mAb) Therapy Eligibility
- Although the patient met high-risk clinical criteria for anti-SARS-CoV-2 monoclonal antibody therapy (immunosuppressed on MMF and prednisone, obesity, hypertension, cardiovascular disease/HFpEF, age 56), **no mAb request was submitted initially**. When an application was later submitted, **it was declined because the patient was outside the treatment eligibility window** (monoclonal antibodies must be administered early in the course of illness, and symptom onset was difficult to pinpoint given very mild/overlapping upper respiratory symptoms).

---

## 2. Evaluation of Factors Affecting Immunosuppressant Management

1. **Duration Since COVID-19 Diagnosis:** Approximately **10–11 days** have elapsed since the positive SARS-CoV-2 RT-PCR (`01/22`–`01/23/2022`).
2. **Current Symptom Status:** The patient's course has been mild (afebrile, no dyspnea or hypoxia), but **persistent nasal congestion** was documented on `01/29` and `01/31`, indicating incomplete symptom resolution.
3. **Adrenal Insufficiency Risk with Chronic Steroid Use:** The patient has been on **chronic daily prednisone 5 mg PO** for ~2 years (`2020–2022`). Abruptly discontinuing or holding prednisone risks **hypothalamic-pituitary-adrenal (HPA) axis suppression and adrenal insufficiency/crisis**, particularly during acute viral illness. Prednisone must therefore be continued.
4. **Specialist Coordination:** **Ophthalmology** is the primary prescribing specialist for the patient's anterior uveitis, bilateral retinal vasculitis, and cystoid macular edema, and is best positioned to assess ocular stability and the risk–benefit balance of pausing versus resuming MMF, in conjunction with **Infectious Diseases** guidance.

---

## 3. Management Recommendations and Rationale

1. **Timing of Mycophenolate Mofetil (CellCept) Resumption:**
   - **Recommendation:** Continue holding **mycophenolate mofetil 1000 mg PO BID** briefly until **nasal congestion has clearly improved/resolved AND at least 10–14 days have elapsed** from COVID-19 diagnosis/symptom onset (target clinical reassessment around **02/05/2022–02/07/2022** to complete the 14-day window if congestion persists), **with Ophthalmology concurrence**.
   - **Rationale:** Per ID e-consult guidance (`DocumentReference/155850`), in symptomatic COVID-19 patients, non-essential/antimetabolite immunosuppressants like MMF should be held for **1–2 weeks (7–14 days) or until clear clinical improvement** to allow adequate viral clearance and reduce the risk of severe COVID-19 progression in a high-risk host. Because nasal congestion was still present on `01/31`, completing the 14-day window / waiting for clear symptom improvement is prudent before restarting MMF at `1000 mg PO BID`.

2. **Corticosteroid Management:**
   - **Recommendation:** **Maintain prednisone 5 mg PO daily without interruption.** Monitor for signs/symptoms of adrenal insufficiency (e.g., worsening fatigue, dizziness, nausea, hypotension) or systemic clinical worsening; **consider a temporary dose increase (stress-dose steroids)** if fever or systemic deterioration develops.
   - **Rationale:** Chronic daily prednisone suppresses the HPA axis; maintaining the baseline 5 mg daily dose prevents adrenal insufficiency and provides ongoing baseline anti-inflammatory coverage for her uveitis/retinal vasculitis while MMF is temporarily held.

3. **Specialist Coordination:**
   - **Ophthalmology:** Coordinate directly with the prescribing ophthalmology team to confirm ocular stability (no active flare of anterior uveitis, retinal vasculitis, or macular edema) and finalize the exact date to resume MMF.
   - **Infectious Diseases:** Follow the `02/01/2022` ID e-consult recommendations; re-consult ID if symptoms worsen, fail to resolve after 14 days, or if new systemic symptoms arise.

4. **Contingency Guidance if Symptoms Persist or Worsen:**
   - **Persistent Mild Symptoms (>14 days):** If mild nasal congestion persists beyond 14 days without systemic progression, re-evaluate clinically and coordinate with **Ophthalmology and Infectious Diseases** to weigh the risk of a **sight-threatening ocular inflammatory flare** against potential prolonged viral shedding before resuming MMF.
   - **Red-Flag / Return Precautions:** Instruct the patient to seek **immediate emergency department care** if she develops fever, shortness of breath, worsening chest tightness, hypoxia, or severe fatigue (especially given her cardiovascular history of aortic repair, HFpEF, and prior VF arrest), and to contact **Ophthalmology urgently** for any eye pain, redness, photophobia, or vision changes.