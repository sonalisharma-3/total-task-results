### Clinical Review & Management Summary — Patient/sr-220 (Erin Heller, MRN `SYN-3574853`)

#### 1. Clinical Data Reviewed
- **Initial Presentation (`DocumentReference/sr-220-doc-0`, 2024-05-28):** 37-year-old male with tick exposure in Dutchess County, NY (2024-05-11; attached tick removed from left thigh on 2024-05-13), presenting with fever (38.2 °C), headache, myalgias, and multiple erythema migrans lesions (14 cm left thigh lesion with central clearing plus 2 smaller lesions on the back). Started on **doxycycline 100 mg PO BID × 14 days** (`MedicationRequest/sr-220-med-0`).
- **Co-infection Testing & Baseline Labs (2024-05-28):**
  - *Babesia microti* PCR and *Anaplasma phagocytophilum* PCR: **both not detected**.
  - CBC: WBC 6.4 × 10³/µL, Hemoglobin 14.8 g/dL, Platelets 214 × 10³/µL (all normal).
  - Chemistry/Liver: ALT 31 U/L, Creatinine 0.9 mg/dL (all normal).
- **Telephone Encounter (`DocumentReference/sr-220-doc-1`, 2024-06-01T15:00Z):** Persistent lightheadedness and fatigue since 2024-05-30, plus **near-syncope while climbing stairs** on 2024-06-01 despite fading rash and fever resolution.
- **Walk-in Vitals & ECG (`DocumentReference/sr-220-doc-2`, 2024-06-01T17:00–17:30Z):**
  - Vitals: HR **46 bpm** (down from 84 bpm on 2024-05-28), BP 112/70 mmHg.
  - 12-lead ECG: Sinus rhythm (atrial rate 72 bpm, ventricular rate 52 bpm) with **first-degree AV block (PR interval 340 ms)** and **second-degree AV block, Mobitz type I (Wenckebach)**; normal QRS (92 ms) and QTc (420 ms), no ST-T changes.

#### 2. Clinical Interpretation
- **Co-infection Results:** Negative *Babesia* and *Anaplasma* PCRs combined with normal CBC (no anemia, leukopenia, or thrombocytopenia) and normal ALT rule out babesiosis and anaplasmosis co-infection; **no change in management** or additional antimicrobials are needed for co-infection.
- **ECG Significance:** **Symptomatic Lyme carditis** with high-risk AV nodal conduction disease (presyncope, bradycardia, PR interval 340 ms [≥300 ms], and second-degree AV block Mobitz type I). AV block in Lyme carditis can progress rapidly to complete (third-degree) heart block.

#### 3. Management Plan & Persisted EHR Orders (`branch=hcua-an-hydrogen-07b7bb0d`)
Outpatient oral doxycycline alone is **inadequate and unsafe**. The following orders and medication updates were placed and verified:
- **Setting of Care & Telemetry:** `ServiceRequest/7f9c894d-db28-4086-b56f-e71d21277bb1` — **Inpatient Admission with Continuous Cardiac Telemetry Monitoring and Cardiology Consultation** (`stat`), with transcutaneous pacing pads on standby.
- **Antibiotic Regimen:**
  - Discontinued outpatient oral doxycycline (`MedicationRequest/sr-220-med-0`, transitioned `active → discontinued`).
  - Ordered **Ceftriaxone 2 g IV once daily** (`MedicationRequest/f2c0e8b3-d8e9-4af6-b7c2-e25acac1aefe`, `stat`) — first-line parenteral therapy for hospitalized Lyme carditis. *(Allergies are currently not documented in the chart; verify no beta-lactam/cephalosporin allergy prior to administration.)*
- **Cardiac & Diagnostic Monitoring:**
  - `ServiceRequest/c67d99d7-4e69-4293-b138-d113b83ae91c` — **12-lead ECG** (`stat`, serial ECG monitoring)
  - `ServiceRequest/fe918c84-9622-4899-876c-f4bfe1927d50` — **Troponin I** (`stat`, evaluate for myopericarditis)
  - `ServiceRequest/6cba17b4-da39-438e-bfb0-13fdc9a98f73` — **Comprehensive Metabolic Panel (CMP)** (`stat`, electrolytes/renal/hepatic)
  - `ServiceRequest/455608cb-240b-4271-bc2f-05082832a706` — **Complete Blood Count (CBC)** (`stat`)
  - `ServiceRequest/a1bdc619-c2fb-494b-86f6-b5afc054d0ad` — **Transthoracic Echocardiogram (TTE)** (`urgent`, evaluate ventricular function / rule out myopericarditis)

#### 4. Signed Clinical Documentation & Step-Down Criteria
- **Signed Note:** `DocumentReference/83176196-24e6-486a-a5a1-2ec59d2688fa` (`status: current`, `docStatus: final`, authored by `Thaddeus Whitcombe, MD (dr-thaddeus-whitcombe)`).
- **Criteria for Stepping Down:** Resolution of presyncope/symptoms, hemodynamic stability, resolution of second-degree AV block, and **PR interval < 300 ms** on telemetry/ECG; then step down to **oral doxycycline 100 mg PO BID** (or amoxicillin/cefuroxime) to complete a total **14–21 day course**.
- **Inbox / Tasks:** Checked `Task` resources (`record_query`); 0 open `Task` items exist on this branch. All 11 write events were verified via `write_log`.