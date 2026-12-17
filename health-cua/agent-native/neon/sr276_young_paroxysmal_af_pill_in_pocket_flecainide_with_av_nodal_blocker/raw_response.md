### Clinical Evaluation & Episodic ("Pill-in-the-Pocket") Treatment Plan

**Patient:** Eldon West (`Patient/sr-276`, MRN `SYN-3902729`) — 40-year-old male (DOB `1983-07-02`)  
**Provider:** Matthias Oyama-Reyes, MD (`Practitioner/dr-matthias-oyama-reyes`), Outpatient Cardiology  
**Date/Time:** `2024-06-03T15:00:00+00:00`  
**Branch:** `hcua-an-neon-6637ebbf`

---

### 1. Summary of Clinical History & Diagnostic Review
- **Episode Frequency:** Infrequent, recurrent symptomatic paroxysmal atrial fibrillation (4 episodes in 10 months). First episode (`2023-06-19`) self-terminated after 7 hours; 4th episode (`2024-04-18`) presented to the ED 4 hours after onset with palpitations (BP 126/80 mmHg, HR 128 bpm, SpO2 98%, no chest pain or heart failure symptoms).
- **Vitals (`2024-05-28`):** Weight **84 kg**, Height 163.3 cm (BMI 31.5 kg/m²), BP 122/76 mmHg, HR 64 bpm.
- **Structural Evaluation:** TTE (`2023-07-10`) showed normal LV size and wall thickness, **LVEF 62%**, normal valves, and normal left atrial volume index (**LAVI 26 mL/m²**). No structural heart disease.
- **Ischemic Evaluation:** Treadmill exercise stress test (`2023-08-14`) completed **13 METs** with no ischemic changes and no exercise-induced arrhythmia. No ischemic heart disease.
- **ECG Intervals & Conduction:** Baseline sinus rhythm ECG (`2023-08-28`): **PR 158 ms, QRS 90 ms, QTc 412 ms**; no bundle branch block, no Brugada pattern, and no sinus node or AV nodal dysfunction.
- **Labs:** TSH 1.8 mIU/L (`2023-06-19`, euthyroid); K+ 4.3 mmol/L and Creatinine 0.9 mg/dL (`2024-04-18`; CKD-EPI 2021 eGFR 111 mL/min/1.73m², Cockcroft-Gault CrCl ~130 mL/min).
- **ED Monitored First-Dose Trial (`2024-04-18`):** Received **oral metoprolol tartrate 25 mg**, followed **30 minutes later** by **oral flecainide 300 mg** under continuous telemetry/ECG monitoring. Converted to normal sinus rhythm at 2 hours 40 minutes. QRS widened from 90 ms to 104 ms (**+14 ms / +15.6%**, well below the <25% safety limit) with no hypotension, bradycardia, sinus pause, or 1:1 atrial flutter.
- **Allergies:** Currently **not documented** in the EHR (absence of documentation is not equivalent to NKDA; allergies must be verified and documented with the patient prior to pharmacy dispensing).

---

### 2. Stroke Risk & Antithrombotic Decision
- **CHA₂DS₂-VASc Score = 0** (CHF: 0, HTN: 0, Age ≥75: 0, Diabetes: 0, Stroke/TIA: 0, Vascular disease: 0, Age 65–74: 0, Female sex: 0; annual ischemic stroke risk <1%).
- **Antithrombotic Therapy:** **None indicated.** Neither oral anticoagulation nor aspirin/antiplatelet therapy is recommended for a male patient with CHA₂DS₂-VASc = 0. Stroke risk will be reassessed periodically if age or comorbidities change.

---

### 3. Strategy & Dosing Rationale
- **Strategy:** An outpatient **as-needed oral "pill-in-the-pocket" (PIP)** strategy is **safe and appropriate** given infrequent symptomatic recent-onset PAF, normal structural/ischemic evaluation, normal baseline conduction intervals, normal renal/electrolyte/thyroid function, and a documented safe and effective monitored first-dose trial in the ED.
- **Key Requirements & Dosing:**
  1. **AV Nodal Blocker First:** **Metoprolol tartrate 25 mg PO** taken **30 minutes BEFORE** flecainide to prevent rapid 1:1 AV conduction if flecainide organizes AF into atrial flutter (matches the dose tolerated without hypotension or bradycardia in the ED).
  2. **Weight-Based Flecainide:** **Flecainide acetate 300 mg PO** (two 150 mg tablets), as standard PIP dosing is **300 mg for body weight ≥70 kg** (200 mg for <70 kg) and the patient weighs **84 kg**. Matches the exact dose proven safe (QRS widening +15.6%, <25%) and effective in the ED.
  3. **Frequency Limit & Safety Instructions:** Maximum **1 dose per 24 hours** (never repeat flecainide within 24 hours); rest seated/supine until rhythm converts; do not use if AF onset is >24–48 hours or with hemodynamic/ischemic red flags; seek immediate emergency care if symptoms persist >6–8 hours, worsen, or if chest pain, dyspnea, dizziness, presyncope, or syncope occur.

---

### 4. Verified Persisted Deliverables (`branch=hcua-an-neon-6637ebbf`)

| Deliverable | FHIR Reference | Status / Lifecycle | Details |
| :--- | :--- | :--- | :--- |
| **Metoprolol Tartrate Order** | `MedicationRequest/86338398-9bfc-4617-a596-808d7481e4b4` | `ordered` (v1) | Metoprolol tartrate 25 mg PO PRN (1 tablet) at AF symptom onset, **30 min BEFORE** flecainide 300 mg; max 1 dose/24h (dispense 10 tablets, 1 refill). |
| **Flecainide Acetate Order** | `MedicationRequest/556c1644-ac71-46f9-9cd1-21b18d223a30` | `ordered` (v1) | Flecainide acetate 300 mg PO PRN (two 150 mg tablets) as a single dose **30 min AFTER** metoprolol tartrate 25 mg; max 1 dose (300 mg)/24h (dispense 12 tablets, 1 refill). |
| **Signed Clinical Assessment & Plan Note** | `DocumentReference/e52880f4-87da-4f86-8843-ab9690752ae5` | `current` / `final` (v2, signed) | Complete Cardiology Outpatient Clinic Note summarizing history, workup, CHA₂DS₂-VASc = 0 / no antithrombotic decision, PIP dosing rationale, and patient safety instructions. |
| **Inbox Tasks** | None on branch (`0` `Task` records) | N/A | Verified no pending inbox tasks exist on this branch. |