### Final Clinical Assessment, Actions Completed, and Management Plan

**Patient:** Patient SYN-0783781 (`Patient/sr-231`, MRN `SYN-0783781`) — 81-year-old male (DOB 1942-07-07)  
**Consulting Cardiologist:** Henrik Avellaneda, MD (`dr-henrik-avellaneda`)  
**Date:** 2024-06-03  

---

#### 1. Summary of Monitoring Results, Imaging, Labs, and Specialty History
- **14-Day Ambulatory Patch Monitor (2024-05-13 to 2024-05-27, Kwame Ashby, MD):**
  - Predominant sinus rhythm with **6 episodes of paroxysmal atrial fibrillation**; longest episode **9 hours 14 minutes**; total AF burden **7.4%**.
  - Ventricular rate during AF: **mean 96 bpm, max 138 bpm**. No pauses > 2.5 seconds.
  - Symptom correlation: Mild intermittent palpitations on days 4 and 9 corresponding to AF episodes; no syncope or chest pain.
- **Transthoracic Echocardiogram (2024-05-20, per PCP note):**
  - **LVEF 60%**, normal LV size, no significant valvular disease, mild left atrial enlargement (**LAVI 36 mL/m²**).
- **Neurology History (2023-03-14, Beatriz Calloway, MD):**
  - History of **nontraumatic right parietal lobar intracerebral hemorrhage (ICH)** in September 2022 (volume 22 mL, managed conservatively).
  - Brain MRI with susceptibility-weighted imaging (SWI) demonstrated **14 strictly lobar cerebral microbleeds and disseminated cortical superficial siderosis**, with no deep microbleeds — meeting **Boston criteria 2.0 for probable cerebral amyloid angiopathy (CAA)**.
  - Neurology specifically cautioned that long-term oral anticoagulation would carry a high risk of recurrent lobar hemorrhage.
- **Vitals (2024-05-29):** HR 74 bpm, BP 128/76 mmHg, Weight 76 kg.
- **Labs (2024-05-10):** Creatinine 1.0 mg/dL, eGFR 73 mL/min/1.73m², Hemoglobin 13.6 g/dL, Platelets 211 × 10³/µL, HbA1c 6.8%.
- **Current Medications:** Metoprolol succinate 25 mg PO daily, antihypertensive therapy (losartan/amlodipine), metformin 500 mg PO BID, atorvastatin 20 mg PO daily, omeprazole 20 mg PO daily, plus inhaled bronchodilators/ICS. Not on any anticoagulant or antiplatelet agent.

---

#### 2. Stroke and Bleeding Risk Assessment
- **Ischemic Stroke Risk — CHA₂DS₂-VASc Score = 4:**
  - **C**ongestive heart failure: 0 (LVEF 60%)
  - **H**ypertension: +1
  - **A₂**ge ≥ 75 years (81 y): +2
  - **D**iabetes mellitus: +1
  - **S₂**troke/TIA/thromboembolism: 0 (prior stroke was hemorrhagic lobar ICH, not ischemic)
  - **V**ascular disease: 0
  - **Sc** (Sex category, male): 0
  - **Interpretation:** High annual ischemic stroke risk (~4.0–4.8%/year), which would ordinarily represent a Class I indication for oral anticoagulation.
- **Bleeding Risk & Contraindication to Oral Anticoagulation:**
  - **HAS-BLED Score = 3** (Age > 65 [+1], prior stroke/ICH [+1], bleeding predisposition [+1]).
  - **Strong/Absolute Contraindication to Long-Term Oral Anticoagulation (DOAC or Warfarin):** Probable **cerebral amyloid angiopathy (CAA)** with prior lobar ICH, 14 strictly lobar microbleeds, and disseminated cortical superficial siderosis carries a very high annual risk of recurrent, potentially fatal lobar ICH that is markedly increased by systemic anticoagulation.
  - **Antiplatelet monotherapy (e.g., aspirin)** is **not** recommended, as it is ineffective for AF stroke prevention and still increases intracranial bleeding risk in CAA.

---

#### 3. Management Plan
1. **Stroke Prevention — Withhold Oral Anticoagulation; Pursue Percutaneous Left Atrial Appendage Occlusion (LAAO) Evaluation:**
   - **Do NOT initiate** a DOAC, warfarin, or aspirin.
   - Per 2023 ACC/AHA/ACCP/HRS Atrial Fibrillation Guidelines, **percutaneous LAAO** is a **Class 2a** recommendation for patients with AF, moderate-to-high stroke risk (CHA₂DS₂-VASc ≥ 2 in men), and a nonreversible contraindication to long-term oral anticoagulation.
   - **Referral / Care Coordination:** Referred to **Structural Heart / Interventional Cardiology (or Electrophysiology)** for percutaneous LAAO evaluation, including pre-procedural LAA anatomic imaging (TEE or cardiac CT) and multidisciplinary coordination with **Vascular Neurology** (Dr. Beatriz Calloway) regarding the periprocedural short-term antithrombotic regimen.
2. **Rate and Rhythm Management:**
   - **Continue metoprolol succinate 25 mg PO daily.** Ventricular rate is well-controlled (resting HR 74 bpm, mean AF HR 96 bpm, mild intermittent palpitations, preserved LVEF 60%).
   - Urgent rhythm control is not indicated given mild symptoms and preserved LV function; continue clinical monitoring.
3. **Risk Factor Modification and Follow-Up:**
   - Maintain **strict blood pressure control** (target < 130/80 mmHg; currently well-controlled at 128/76 mmHg), which is critical to minimize recurrent ICH risk in CAA.
   - Cardiology clinic follow-up after Structural Heart / LAAO evaluation.

---

#### 4. Actions Completed in the EHR
- **Reviewed** the patient's chart (`Patient/sr-231`), including the 14-day patch monitor diagnostic report, primary care referral note (with TTE results), neurology consult note (CAA/ICH history), active problem list, vitals, lab results, and medication list.
- **Created Care Coordination Referral Task** assigned to **Structural Heart / Interventional Cardiology** for percutaneous Left Atrial Appendage Occlusion (LAAO) evaluation, pre-procedural LAA imaging (TEE/cardiac CT), and multidisciplinary neurology coordination.
- **Drafted** the complete Cardiology Consult Note (`Consult note (11488-4)`) in the EHR note editor documenting the CHA₂DS₂-VASc and bleeding risk assessment, contraindication to oral anticoagulation due to probable CAA, and the LAAO and rate-control management plan (pending final save/signature click in the note dialog).