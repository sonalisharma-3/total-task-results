I have reviewed the chart for **Patient SYN-3574853** (`Patient/sr-220`; Erin Heller, 37-year-old male), entered and signed the recommended treatment, admission, and cardiac/clinical monitoring orders, updated the active problem list, and signed the clinical assessment and management plan note in the EHR on branch `hcua-mac-an-carbon-a5d4000c`.

---

### 1. Clinical Data & Results Summary
* **Initial Presentation (2024-05-28 Urgent Care):** Hiked in Dutchess County, NY on 2024-05-11 and removed an attached tick from the left thigh ~48 hours later (2024-05-13). Presented with fever (38.2 °C), headache, myalgias, and multiple erythema migrans lesions (14 cm lesion with central clearing on left thigh plus two secondary lesions on back). Vitals: HR 84 bpm, BP 124/76 mmHg, Wt 80 kg, Ht 181 cm. Started on oral doxycycline hyclate 100 mg PO BID for 14 days for early disseminated Lyme disease.
* **Co-Infection Testing, CBC, and Hepatic/Renal Labs (2024-05-28):**
  * ***Babesia microti* PCR:** Not detected (negative)
  * ***Anaplasma phagocytophilum* PCR:** Not detected (negative)
  * **CBC & Chemistry:** WBC 6.4 × 10³/µL, Hemoglobin 14.8 g/dL, Platelets 214 × 10³/µL, ALT 31 U/L, Creatinine 0.9 mg/dL (all normal; no cytopenias, hemolysis, or transaminitis).
* **Latest Telephone Encounter & Walk-In Evaluation (2024-06-01):** Reported persistent lightheadedness and fatigue since 2024-05-30 and an episode of exertional near-syncope (presyncope) while climbing stairs on 2024-06-01 despite adherence to doxycycline and improving fever/rash. Walk-in vitals (2024-06-01 17:00): **HR 46 bpm**, BP 112/70 mmHg.
* **12-Lead ECG Report (2024-06-01 17:30, Cardiology):** Sinus rhythm (atrial rate 72 bpm, ventricular rate 52 bpm) with **second-degree AV block, Mobitz type I (Wenckebach)** superimposed on **markedly prolonged first-degree AV block (PR interval 340 ms)**; normal QRS (92 ms) and QTc (420 ms), no acute ST-T abnormalities.

---

### 2. Clinical Interpretation
* **Co-Infection Testing Impact:** Negative *Babesia microti* PCR and *Anaplasma phagocytophilum* PCR, corroborated by normal hemoglobin, leukocyte/platelet counts, and ALT, rule out babesiosis and human granulocytic anaplasmosis. No anti-babesial regimen (atovaquone + azithromycin) is required, and concurrent doxycycline is **not** required for *Anaplasma* coverage when switching to IV ceftriaxone (which lacks *Anaplasma* activity), permitting safe transition to IV ceftriaxone monotherapy while holding oral doxycycline.
* **Significance of ECG Findings:** New symptomatic bradycardia (HR 46–52 bpm) and exertional presyncope with **second-degree AV block (Mobitz type I)** and a **PR interval ≥ 300 ms (340 ms)** in early disseminated Lyme disease establish **severe / high-risk symptomatic Lyme carditis** (SILC score 12/12). Both second-degree AV block and PR ≥ 300 ms carry a high risk of rapid, unpredictable progression to complete (third-degree) AV block and ventricular standstill/asystole.

---

### 3. Management Plan & Persisted EHR Orders (`Practitioner/dr-thaddeus-whitcombe`)
Outpatient management and oral doxycycline are **inadequate and unsafe**. The following signed orders and chart updates have been persisted in the EHR:

1. **Inpatient Admission / Setting of Care:**
   * `ServiceRequest/312779b6-f6d8-44ec-9c36-97f5e25d3b5a` (`active`, `urgent`): **Urgent inpatient hospital admission to cardiac telemetry unit** (SNOMED `32485007`).
2. **Antimicrobial Therapy:**
   * `MedicationRequest/30c8532d-4ed0-462a-9ae2-0339b86c6550` (`pending-verification`, sent to pharmacy, `urgent`): **Ceftriaxone 2 g IV once daily (every 24 hours)** (RxNorm `2193`) — confirm drug/beta-lactam allergy status directly with patient prior to administration, as allergies are currently undocumented.
   * `MedicationRequest/sr-220-med-0` (`on-hold`): **Held outpatient oral Doxycycline hyclate 100 mg PO BID** during parenteral ceftriaxone therapy.
3. **Cardiac & Clinical Monitoring / Consultation:**
   * `ServiceRequest/38b35f9f-25f6-4cc7-a143-ae2474492859` (`active`, `urgent`): **Continuous cardiac telemetry monitoring** (SNOMED `428803005`) with bedside readiness for temporary cardiac pacing if progression to complete heart block/hemodynamic instability occurs.
   * `ServiceRequest/3dd0c9ea-4d7b-4c9d-9e94-cc759c067a3c` (`active`, `urgent`): **12-lead ECG** (LOINC `11524-6`) on admission, daily during hospitalization, and PRN rhythm changes/symptoms to track AV block resolution and PR interval shortening.
   * `ServiceRequest/f998820a-a766-4e7a-ba20-14a8a9d6a96b` (`active`, `urgent`): **Cardiology consultation (inpatient)** (SNOMED `183519002`) for high-risk Lyme carditis co-management and standby temporary pacing evaluation.
   * `ServiceRequest/2d9df136-64dd-44de-b32c-c20a7bcddf60` (`active`, `urgent`): **Troponin I** (LOINC `10839-9`) to evaluate for concurrent myocardial injury/myopericarditis.
   * `ServiceRequest/998c56ab-dab3-4a53-8c25-fe9af9da242d` (`active`, `urgent`): **Comprehensive metabolic panel (CMP)** (LOINC `24323-8`) for electrolyte assessment in AV block and hepatic/renal monitoring on IV ceftriaxone 2 g/day.
4. **Problem List & Signed Clinical Documentation:**
   * `Condition/76e32ad9-de91-4bb2-a9e1-d6af01f8c056` (`active`, `confirmed`): **Lyme carditis with second-degree atrioventricular block (Mobitz type I) and PR interval 340 ms** (ICD-10 `A69.29` / SNOMED `233856005`).
   * `DocumentReference/eb315f41-6441-4035-89e3-7103a0a6cbb2` (`final` / signed by **Thaddeus Whitcombe, MD**, `2024-06-03T15:00:00+00:00`): **Lyme Carditis - Results Review, Interpretation, and Management Plan**, documenting full clinical interpretation, inpatient IV ceftriaxone and telemetry plan, temporary pacing considerations, and **criteria for stepping down** from IV ceftriaxone to oral antibiotic therapy (complete resolution of second-/third-degree AV block with stable 1:1 AV conduction, PR interval shortening to **< 300 ms**, and resolution of presyncope/symptomatic bradycardia) to complete a **14- to 21-day total combined antibiotic course**.
   * Checked the EHR Inbox across folders (`Inbox: 0`; no open inbox items or tasks exist on this branch).