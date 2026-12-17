# Post-GI Bleed Follow-Up Assessment & Management Plan

**Date/Time:** 2024-06-03 15:00 UTC  
**Patient:** Cedrick Rolfson (MRN: `SYN-6794322` / `Patient/sr-249`) | DOB: 1951-06-09 (72-year-old male)  
**Provider:** Lucas Ferreira-Nwosu, MD (`Practitioner/dr-lucas-ferreira-nwosu`), Primary Care Clinic  

---

## 1. Hospitalization & Post-Discharge Review

- **Admission & Bleeding Source (2024-05-18 to 2024-05-21):** Admitted with painless hematochezia due to presumed **sigmoid diverticular hemorrhage**. Bleeding ceased spontaneously after transfusion of 1 unit of packed red blood cells (PRBCs), with no further hematochezia during hospitalization or after discharge.
- **Endoscopic Findings (Colonoscopy, 2024-05-20):** Extensive sigmoid diverticulosis **without stigmata of recent bleeding** (no active oozing, visible vessel, or adherent clot), no polyps, and no other mucosal or neoplastic bleeding source identified.
- **Hemoglobin Trend & Relevant Labs:**
  - **2024-04-10 (Baseline):** 13.4 g/dL
  - **2024-05-18 (Admission nadir):** 9.6 g/dL (transfused 1 unit PRBC)
  - **2024-05-21 (Hospital discharge):** 11.2 g/dL
  - **2024-05-31 (Outpatient post-discharge PCP visit):** **11.9 g/dL** (recovering +0.7 g/dL post-discharge)
  - **Other Baseline Data (2024-05-31):** Creatinine **1.1 mg/dL** (CKD-EPI eGFR ~71 mL/min/1.73m²; Cockcroft-Gault CrCl ~70 mL/min), Platelets **228 × 10³/µL**, Weight **81 kg**, BP **132/78 mmHg**.
- **Medications Held & Active Regimen:**
  - **Held:** **Apixaban 5 mg PO twice daily** (indicated for persistent atrial fibrillation) was held on admission (2024-05-18), remained held at discharge (2024-05-21) with recommendation to reconsider resumption in 7–14 days if no further bleeding, and was deferred at the 2024-05-31 clinic check until today's visit (2024-06-03).
  - **Continued & Adherent:** Metoprolol succinate 50 mg ER PO once daily, Metformin hydrochloride 500 mg PO twice daily, and Simvastatin 10 mg PO once daily. No NSAID or antiplatelet use.

---

## 2. Thrombotic & Bleeding Risk Assessment and Dosing Rationale

- **Thrombotic / Stroke Risk (`CHA₂DS₂-VASc`):**
  - Calculated **`CHA₂DS₂-VASc` = 3** (Age 65–74 [+1], Essential hypertension [+1], Type 2 diabetes mellitus [+1]; male sex, no documented HF, prior stroke/TIA, or vascular disease; note that the discharge summary listed 4, though age at 2024-06-03 is 72 years).
  - Whether scored 3 or 4, annual ischemic stroke/systemic embolism risk is high (~3.2%–4.0%/year without anticoagulation), establishing a strong **Class I indication** for oral anticoagulation in persistent atrial fibrillation.
- **Bleeding Risk (`HAS-BLED` & Clinical Trajectory):**
  - Calculated **`HAS-BLED` = 2** (Age >65 [+1], Prior major GI bleed [+1]; BP well-controlled at 132/78 mmHg, normal renal/hepatic function, no prior stroke, no concomitant NSAIDs/antiplatelets, no documented excess alcohol).
  - Modifiable bleeding risks are absent/controlled. Diverticular bleeding resolved spontaneously 16 days ago (13 days post-discharge), colonoscopy showed no high-risk stigmata, stools remain brown/normal, and hemoglobin has steadily increased from 9.6 → 11.2 → 11.9 g/dL.
- **Timing Decision — Resume Today (2024-06-03):**
  - Guideline and observational data (AHA/ACC/HRS, ACG/ASGE) demonstrate that resuming DOAC therapy **~7–14 days** after hemostasis following lower GI bleeding significantly reduces thromboembolic events and all-cause mortality, outweighing the risk of recurrent GI bleeding. Today (day 13 post-discharge, day 16 post-bleed onset) is within the optimal target window to resume anticoagulation.
- **Dose Selection — Resume Full Standard Dose (`Apixaban 5 mg PO Twice Daily`):**
  - Although the inpatient pharmacy discharge note suggested considering reduced-dose apixaban 2.5 mg twice daily to lower bleeding risk, FDA labeling and ACC/AHA/HRS AF guidelines specify dose reduction to 2.5 mg BID **only when ≥2 of 3 criteria are met**:
    1. **Age ≥ 80 years:** Not met (**72 years**)
    2. **Body weight ≤ 60 kg:** Not met (**81 kg**)
    3. **Serum creatinine ≥ 1.5 mg/dL:** Not met (**1.1 mg/dL**; CrCl ~70 mL/min)
  - Because Mr. Rolfson meets **0 of 3 dose-reduction criteria**, empiric off-label underdosing (2.5 mg BID) is **inappropriate** and associated with higher rates of thromboembolic stroke and mortality without proven reduction in major GI rebleeding. Standard **Apixaban 5 mg orally twice daily** is therefore recommended and ordered.

---

## 3. Actions Completed in the EHR

1. **Medication Order Placed & Submitted to Pharmacy:**
   - **Apixaban 5 MG Oral Tablet** (`RxNorm 1364445`) — **5 mg, Oral, Twice daily (BID)** (`MedicationRequest/7dbd2dbb-7657-4300-b402-6c6976dbd41d`, ordered by `Practitioner/dr-lucas-ferreira-nwosu` and sent to pharmacy / `pending-verification`).
2. **Follow-Up Laboratory Monitoring Order Placed:**
   - **Complete Blood Count (CBC)** (`LOINC 58410-2`) — active routine order (`ServiceRequest/d73f9020-9b53-443b-aabe-a9b3a9487b18`) to recheck hemoglobin stability after resuming apixaban.
3. **Clinical Documentation Note Entered:**
   - Comprehensive progress note titled *"Post-GI Bleed Follow-Up & Anticoagulation Resumption Assessment"* (`DocumentReference/b571df90-ca80-4ce6-bcd0-d060afe8e8aa`) saved in the patient's chart detailing the hospitalization review, stroke/bleeding risk stratification, full-dose 5 mg BID rationale, and follow-up plan *(note: saved in preliminary/draft status at the time tool calls concluded; ready for final signature click)*.

---

## 4. Ongoing Management & Follow-Up Plan

- **Anticoagulation & Home Medications:**
  - Start **Apixaban 5 mg orally twice daily** today (2024-06-03).
  - Continue **Metoprolol succinate 50 mg ER PO once daily** (AF rate control/HTN), **Metformin HCl 500 mg PO twice daily** (T2DM), and **Simvastatin 10 mg PO once daily** (hyperlipidemia).
- **GI Bleeding Risk Mitigation & Precautions:**
  - Strictly avoid all **NSAIDs** (e.g., ibuprofen, naproxen—including for any future gout flares), non-prescribed aspirin, and other antiplatelet agents.
  - Maintain a high-fiber diet and adequate hydration to prevent constipation/straining.
  - **Red-Flag Return Precautions:** Instructed patient to hold apixaban and present immediately to the Emergency Department for any bright red blood per rectum, maroon stools, black/tarry stools (melena), lightheadedness, orthostasis, syncope, chest pain, dyspnea, or acute focal weakness.
- **Follow-Up & Monitoring:**
  - Obtain **repeat CBC** in **2–4 weeks** (or sooner if any symptoms occur) to confirm stable/recovering hemoglobin on resumed apixaban; monitor serum creatinine/renal function at least annually.
  - Follow up in **Primary Care Clinic in 2–4 weeks** to review repeat hemoglobin, assess medication adherence/tolerance, and update formal allergy documentation in the chart.
  - Complete scheduled **outpatient Gastroenterology** follow-up per hospital discharge recommendations.