### Clinical Review & Episodic Treatment Plan — Patient/sr-276 (Eldon West, MRN SYN-3902729)

#### 1. History & Clinical Review
- **Demographics & Vitals (2024-05-28):** 40-year-old male (DOB 1983-07-02), weight **84 kg**, height 163.3 cm (BMI 31.5 kg/m²), BP 122/76 mmHg, HR 64 bpm.
- **Episode Frequency:** Paroxysmal atrial fibrillation (AF) with **4 symptomatic episodes over 10 months** (first episode 2023-06-19 self-terminated after 7 hours; 4th episode 2024-04-18 presented to the ED 4 hours after onset).
- **Structural & Ischemic Evaluation:**
  - **Transthoracic Echocardiogram (2023-07-10):** Normal LV size and wall thickness, **LVEF 62%**, normal valves, normal LA volume index (26 mL/m²). No structural heart disease.
  - **Treadmill Exercise Stress Test (2023-08-14):** Completed 13 METs with **no ischemic changes** and no exercise-induced arrhythmia. No ischemic heart disease.
  - **Labs:** TSH 1.8 mIU/L (2023-06-19, normal); Creatinine 0.9 mg/dL (2024-04-18, eGFR 111 mL/min/1.73m², normal); Potassium 4.3 mmol/L (2024-04-18, normal).
- **ECG Intervals:**
  - **Baseline sinus rhythm (2023-08-28):** PR 158 ms, QRS 90 ms, QTc 412 ms; no bundle branch block or Brugada pattern.
  - **ED AF presentation (2024-04-18):** AF at 128 bpm, QRS 90 ms.
  - **Post-conversion sinus rhythm (2024-04-18):** QRS 104 ms (+14 ms / +15.6% from baseline, well below the >25% or >120 ms toxicity threshold).
- **ED Treatment Course (2024-04-18):** Given oral **metoprolol tartrate 25 mg**, followed **30 minutes later** by a single oral **flecainide 300 mg** dose under telemetry monitoring. Converted to normal sinus rhythm in **2 hours 40 minutes** with no hypotension, bradycardia, or atrial flutter (1:1 AV conduction).

#### 2. Stroke Risk & Antithrombotic Decision
- **CHA₂DS₂-VASc Score = 0:** Age 40 (0), Male (0), no CHF/LV dysfunction (0), no hypertension (0), no diabetes (0), no prior stroke/TIA/thromboembolism (0), no vascular disease (0).
- **Antithrombotic Therapy:** **Not indicated** (annual stroke risk <1%; neither oral anticoagulation nor antiplatelet therapy is recommended).

#### 3. Strategy & Dosing Rationale
- **Pill-in-the-Pocket (PIP) Eligibility & Safety:** An as-needed oral strategy is **safe and appropriate** given infrequent symptomatic episodes, absence of structural or ischemic heart disease, normal baseline conduction/intervals, normal renal/electrolyte/thyroid function, and **successful prior supervised ED testing** without adverse events.
- **AV Nodal Blocker Requirement:** **Metoprolol tartrate 25 mg PO** must be taken **30 minutes prior** to flecainide for every episode to prevent Class IC-induced organization of AF into atrial flutter with 1:1 AV conduction.
- **Flecainide Dosing:** Because the patient weighs **84 kg** (≥ 70 kg), the guideline-recommended single oral dose is **300 mg** (three 100 mg tablets), matching the safe and effective ED dose.

#### 4. Persisted EHR Orders & Documentation (`hcua-an-hydrogen-9c1b88f4`)
- **Signed Medication Orders:**
  1. **Metoprolol tartrate 25 mg oral tablet** (`MedicationRequest/0a52ad69-714a-4c9a-afe5-42f992637d4f`, lifecycle: `ordered`): Take 25 mg (1 tablet) PO once at onset of AF episode, 30 minutes **before** flecainide 300 mg. Max 1 dose per 24 hours.
  2. **Flecainide acetate 100 mg oral tablet (300 mg single dose)** (`MedicationRequest/4680b8ad-07a6-41f4-9cb9-70fef102ca0e`, lifecycle: `ordered`): Take 300 mg (three 100 mg tablets) PO once, 30 minutes **after** metoprolol tartrate 25 mg. Max 1 dose per 24 hours.
- **Signed Assessment & Plan Note:**
  - `DocumentReference/8f4bb647-a28f-46cb-bdd1-2ddbda175638` (`status: current`, `docStatus: final`, version 2), authored and signed by Matthias Oyama-Reyes, MD (`Practitioner/dr-matthias-oyama-reyes`), documenting the full clinical review, CHA₂DS₂-VASc = 0 assessment, PIP rationale, dosing, and patient instructions (rest 3–4 hours after dosing; max 1 dose/24h; seek emergency care if AF persists >6–8 hours or if chest pain, dyspnea, dizziness, or syncope occurs; confirm no drug allergies prior to dispensing as allergies are not yet documented in the chart).