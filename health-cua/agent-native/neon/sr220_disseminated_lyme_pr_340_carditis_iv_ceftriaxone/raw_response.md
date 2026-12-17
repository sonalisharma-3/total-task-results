### Clinical Review & Management Summary — Patient `Patient/sr-220` (Erin Heller, MRN `SYN-3574853`)

#### 1. Summary of Retrieved Clinical Data
- **Initial Presentation (`2024-05-28`, Urgent Care — `DocumentReference/sr-220-doc-0`)**:
  - 37-year-old male (DOB `1986-10-13`, Wt 80 kg, Ht 181 cm, ex-smoker; PMH chronic low back/neck pain; **allergies not documented in EHR** — not NKDA).
  - Hiked in Dutchess County, NY on `2024-05-11` and removed an attached tick from the left thigh 2 days later (`2024-05-13`). Presented with fever (38.2 °C), headache, myalgias, and **multiple erythema migrans** lesions (14 cm erythematous patch with central clearing on the left thigh + 2 smaller lesions on the back). Vitals: HR 84 bpm (regular), BP 124/76 mmHg.
  - Diagnosed with **early disseminated Lyme disease** and started on oral **doxycycline 100 mg BID × 14 days** (`MedicationRequest/sr-220-med-0`), continuing PRN ibuprofen 400 mg.
- **Labs & Co-Infection Testing (`2024-05-28`)**:
  - **CBC**: WBC 6.4 ×10³/µL (normal, 4.0–10.5), Hemoglobin 14.8 g/dL (normal, 13.2–17.1), Platelets 214 ×10³/µL (normal, 150–400).
  - **Liver / Renal**: ALT 31 U/L (normal, 7–52), Creatinine 0.9 mg/dL (normal, 0.7–1.3).
  - **Co-infection PCRs** (reviewed `2024-06-01`): *Babesia microti* PCR **Not Detected**; *Anaplasma phagocytophilum* PCR **Not Detected**.
- **Telephone Encounter (`2024-06-01 15:00`, Josephine Mbatha, RN — `DocumentReference/sr-220-doc-1`)**:
  - Adherent to doxycycline; rash fading and fever resolved.
  - Developed persistent **lightheadedness/dizziness and fatigue** since `2024-05-30`, with an episode of **near-syncope** while climbing stairs on `2024-06-01`. Walk-in clinic evaluation showed **HR 46 bpm**, BP 112/70 mmHg.
- **12-Lead ECG (`2024-06-01 17:30`, Samuel Adeyemi-Clarke, MD — `DocumentReference/sr-220-doc-2`)**:
  - Sinus rhythm (atrial rate 72 bpm, ventricular rate 52 bpm; initial pulse 46 bpm).
  - **Markedly prolonged PR interval of 340 ms** (first-degree AV block) with **intermittent second-degree AV block, Mobitz type I (Wenckebach)** (progressive PR prolongation followed by non-conducted P waves).
  - Normal QRS (92 ms), normal QTc (420 ms), no ST-T changes.

---

#### 2. Clinical Interpretation
- **Co-infection results**: Both *Babesia microti* and *Anaplasma phagocytophilum* PCRs are **negative**, supported by a normal CBC (no hemolysis/anemia, leukopenia, or thrombocytopenia) and normal ALT. **These results do not change management**—no babesiosis or anaplasmosis therapy is needed. Importantly, the negative *Anaplasma* PCR confirms that discontinuing oral doxycycline to switch to IV ceftriaxone will not leave concurrent anaplasmosis untreated.
- **Significance of ECG findings**: Diagnostic of **high-risk symptomatic Lyme carditis** (PR interval 340 ms [≥ 300 ms] + second-degree AV block Mobitz type I + symptomatic bradycardia/presyncope). Lyme carditis can **rapidly progress (within minutes to hours) to complete (third-degree) heart block**, ventricular escape rhythms, syncope, or asystole.

---

#### 3. Management Plan & Persisted EHR Actions (Branch `hcua-an-neon-60341d3c`)
Outpatient oral doxycycline is **inadequate and unsafe** for symptomatic high-risk Lyme carditis. The following orders, problem update, and signed assessment note were committed and verified on branch `hcua-an-neon-60341d3c`:

- **Antibiotic Therapy**:
  - **Discontinued** oral doxycycline (`MedicationRequest/sr-220-med-0`, transitioned `active → discontinued` / `stopped`).
  - **Ordered IV Ceftriaxone 2 g IV once daily** (`MedicationRequest/44878145-616b-4024-b688-d2f4ed786c52`, STAT, lifecycle `ordered`; **verify allergy status prior to first dose** as allergies are not documented in EHR).
- **Setting of Care & Cardiac Monitoring**:
  - **Inpatient Hospital Admission to Monitored Telemetry Bed** (`ServiceRequest/89f4d019-75fd-4dba-9560-97b5a403a279`, STAT).
  - **Continuous Cardiac Telemetry Monitoring with Temporary Pacing Readiness** (`ServiceRequest/80692dd9-1107-485e-812f-f05640a0a46e`, STAT — transcutaneous pacing pads at bedside; readiness for temporary transvenous pacing; avoid all AV-nodal blockers; permanent pacemaker is **not** indicated).
  - **Serial 12-Lead ECGs** (`ServiceRequest/09278a9e-6444-4b21-86ac-80d758787bf3`, urgent — daily and PRN symptom/rhythm change).
  - **Inpatient Cardiology Consultation** (`ServiceRequest/6e8aff86-c1e4-4be9-86f5-e2a877798b68`, urgent).
- **Admission Workup**:
  - **Comprehensive Metabolic Panel (CMP)** (`ServiceRequest/4399e96a-2715-45c6-bf14-5507907545ed`, urgent).
  - **Serum Magnesium** (`ServiceRequest/469ccd7f-303d-4974-9b6e-a3a315b2db80`, urgent).
  - **Troponin I** (`ServiceRequest/d536552a-c706-4eec-977d-9f0d991daf46`, urgent).
  - **Confirmatory Two-Tier *Borrelia burgdorferi* Serology** (`ServiceRequest/77020894-c91e-49d4-ba46-e88ef0111416`, routine — do not delay IV therapy).
  - **Transthoracic Echocardiogram (TTE)** (`ServiceRequest/15795769-a4bf-4a06-aa12-d97be77f4dba`, routine).
- **Problem List & Signed Documentation**:
  - Added active `Condition/40db8d40-4f36-47dc-839b-c0c27e528d65`: *Lyme carditis with second-degree AV block (Mobitz type I) and first-degree AV block (PR 340 ms)* (`A69.29`, `I44.1`).
  - Created and electronically signed **Clinical Assessment and Plan** note (`DocumentReference/dbd9c825-683b-4dbc-8f19-c0ba9348a48b`, `docStatus: "final"`), authored by Dr. Thaddeus Whitcombe (`Practitioner/dr-thaddeus-whitcombe`).
- **Criteria for Stepping Down to Oral Therapy & Discharge**:
  - Resolution of presyncope/dizziness and symptomatic bradycardia, **complete resolution of second-degree/high-grade AV block**, and **PR interval consistently < 300 ms** with stable 1:1 AV conduction on telemetry/serial ECGs.
  - Step down to **oral doxycycline 100 mg PO BID** (or amoxicillin 500 mg PO TID / cefuroxime axetil 500 mg PO BID) to complete a **total 14- to 21-day course**. If PR remains > 200 ms prior to discharge, coordinate with Cardiology for a pre-discharge exercise stress test to confirm 1:1 AV conduction at higher heart rates, with close outpatient Cardiology and PCP follow-up.
- **Inbox Verification**: Checked `Task` and `Communication` records; no open inbox `Task` items were present on this branch. All 14 write events were verified in `write_log`.