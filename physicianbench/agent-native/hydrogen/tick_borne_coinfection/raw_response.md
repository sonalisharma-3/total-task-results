# Tick-Borne Infection Workup and Co-Infection Assessment

**Date/Time:** 2023-07-28T22:23:00Z  
**Patient:** `MRN9639245200` (33-year-old male, DOB: 1990-03-07)  
**Author:** Emily Santos, MD (`Practitioner/dr-emily-santos`) — Internal Medicine, Primary Care Clinic  
**Reason for Review:** Flagged positive *Babesia microti* IgM serology (`1:40`) in a patient on doxycycline for acute Lyme disease  

---

## 1. Clinical Summary & Pertinent History

- **Demographics & Immune Status:** 33-year-old immunocompetent male (no asplenia, malignancy, HIV, or immunosuppressive therapy).
- **Past Medical & Surgical History:**
  - Seizure disorder (`G40.909`; levetiracetam 1,000 mg PO).
  - Left pectoralis major tendon tear, s/p surgical repair on 03/14/2023 (currently in physical therapy rehabilitation).
  - History of knee surgery (`Z98.890`).
- **Allergies:** No known drug allergies (NKDA) documented in clinical notes (`DocumentReference/117462`, `117464`, `117467`), though the structured FHIR `AllergyIntolerance` list is currently unrecorded and should be formally updated.
- **Initial Presentation & Clinical Course:**
  - **~3 weeks prior to 07/06/2023:** Traveled to a Lyme-endemic region on the East Coast (no known tick bite recalled).
  - **07/06/2023 (Initial Visit):** Presented with a target-like erythematous macular lesion on the right posterior shoulder (erythema migrans), 1 week of marked fatigue, feverishness/chills (measured 99°F), night sweats, headache, severe neck pain (worse in the morning, improving during the day; no meningeal signs), and right knee pain/trace effusion. Vitals: BP 117/59 mmHg, HR 45 bpm (patient-reported baseline), Temp 36.5°C (97.7°F), SpO2 100%, Weight 83.6 kg. Started on **doxycycline hyclate 100 mg PO BID × 14 days**. Infectious Diseases attending agreed oral doxycycline is appropriate for non-toxic possible early Lyme meningitis; ID fellow recommended a baseline 12-lead ECG.
  - **07/07/2023 (Follow-Up & ECG):** Marked improvement in fatigue, headache, and neck pain. Neck supple; Brudzinski and Kernig signs negative. Vitals: BP 111/68 mmHg, HR 55 bpm, Temp 36.4°C (97.6°F), SpO2 100%. Baseline 12-lead ECG obtained.
  - **07/19/2023 (Telemedicine Follow-Up):** Completing initial 14-day doxycycline course; rash and headache resolved, right knee swelling improving. Doxycycline extended for an additional 14 days (`07/19/2023` to `08/02/2023`) pending ID clinic evaluation. Lyme serology w/ reflex Western Blot, CBC w/ diff, CMP, *Anaplasma phagocytophilum* Ab, *Babesia microti* IgG/IgM, and *Leptospira* IgM ordered.
  - **07/27/2023 (Telephone Encounter):** Patient reports overall well-being, complete resolution of knee swelling, and no fever, diaphoresis, or fatigue. ID e-consult submitted.

---

## 2. Interpretation of Serologic, Laboratory, and ECG Findings

### A. Tick-Borne & Infectious Serologies (`07/24/2023 – 07/26/2023`)
- **Lyme Disease:**
  - *Lyme Ab Screen (`07/25/2023`):* **4.36** (Positive/Elevated).
  - *Lyme Western Blot (`07/26/2023`):* **IgM POSITIVE** (3/3 IgM bands reactive: **23 kD, 39 kD, 41 kD**; meets CDC criteria of ≥2/3 bands); **IgG NEGATIVE** (only 41 kD reactive; 18, 23, 28, 30, 39, 45, 58, 66, 93 kD non-reactive, expected in early infection <4–6 weeks).
  - *Interpretation:* Confirms **acute early Lyme disease** (likely early disseminated given prior neck pain/headache and knee effusion, now resolved).
- ***Anaplasma phagocytophilum* (`07/24/2023`):** IgG `<1:64` (Negative), IgM `<1:20` (Negative). No evidence of human granulocytic anaplasmosis.
- ***Leptospira* Ab IgM (`07/25/2023`):** Negative.
- ***Babesia microti* (`07/26/2023`):** **IgM `1:40`** (low/borderline positive); **IgG `<1:16`** (Negative).
  - *Significance:* An isolated low-titer *Babesia* IgM (`1:40`) with negative IgG does **not** confirm active babesiosis. *Babesia* IgM serology has a high false-positive rate and is prone to cross-reactivity during other acute infections, including *Borrelia burgdorferi* (Lyme disease). Per IDSA guidelines, serology alone cannot establish active parasitemia or justify initiating anti-babesia antimicrobial therapy; **direct parasite detection** via **peripheral blood smear** and/or ***Babesia microti* PCR** is required.

### B. Complete Blood Count & Comprehensive Metabolic Panel (`07/22/2023`)
- **CBC with Differential (`07/22/2023T02:46:00`):**
  - WBC `5.85 K/uL` (Neutrophils 56.1% / `3.52 K/uL`, Lymphocytes 33.1% / `1.97 K/uL`, Monocytes 7.9%, Eosinophils 2.0%, Basophils 0.7%), RBC `5.34 MIL/uL`, **Hemoglobin `15.31 g/dL`**, Hematocrit `47.2%`, MCV `91.94 fL`, RDW `12.17%`, **Platelets `274.54 K/uL`**.
  - *Interpretation:* Completely normal. Active, clinically significant babesiosis classically causes **hemolytic anemia** and **thrombocytopenia** (and anaplasmosis causes leukopenia and thrombocytopenia). The absence of anemia or thrombocytopenia argues strongly against active, clinically significant babesiosis.
- **CMP (`07/22/2023T02:52:00`):**
  - Na `135.2 mmol/L`, K `4.08 mmol/L`, Cl `98.25 mmol/L`, CO2 `29.01 mmol/L`, BUN `14.58 mg/dL`, Creatinine `0.85 mg/dL` (eGFR `117 mL/min/1.73 m²`), Glucose `88.4 mg/dL`, Albumin `5.2 g/dL`, Alk Phos `75.11 U/L`, **AST `30.53 U/L`**, **ALT `36.85 U/L`**, **Total Bilirubin `1.4 mg/dL`**.
  - *Interpretation:* Normal renal function and normal transaminases (no AST/ALT elevation). There is an isolated, mild elevation in **total bilirubin (`1.4 mg/dL`)**. While hemolysis can elevate indirect bilirubin, in the presence of a normal hemoglobin (`15.31 g/dL`) and complete absence of systemic symptoms, this is unlikely to represent active hemolytic babesiosis (may be incidental or Gilbert syndrome), though hemolysis markers should be checked alongside confirmatory *Babesia* testing.

### C. 12-Lead ECG (`07/07/2023T17:32:00`)
- **Measurements:** HR `49 bpm` (RR `1228 ms`), **PR `161 ms`**, QRS `106 ms`, QT/QTc `410/370 ms`, P axis `65°`, QRS axis `141°` (right axis deviation), T axis `62°`.
- **Automated Impression:** *Abnormal ECG; Sinus bradycardia; Probable right ventricular hypertrophy; ST elevation suggests acute pericarditis.*
- **Interpretation & Cardiac Follow-Up:**
  - The **PR interval is normal (`161 ms`)** with **no evidence of AV block** (first-, second-, or third-degree AV block is the hallmark of Lyme carditis).
  - Sinus bradycardia (`49 bpm`) is consistent with this young athletic patient's reported baseline (`~45 bpm`), and he has remained completely free of cardiac symptoms (no chest pain, dyspnea, palpitations, presyncope, or syncope).
  - Automated ECG flags for ST elevation ("acute pericarditis") and RVH/right axis deviation are frequently benign variants (e.g., early repolarization) in young, healthy males.
  - **Urgent cardiology referral or telemetry is not warranted** at this time; however, a **routine follow-up 12-lead ECG** is warranted to document stability/resolution of the ST-elevation/pericarditis flag and confirm continued absence of PR prolongation or AV conduction delay.

---

## 3. Management Plan

### 1. Empiric Babesiosis Treatment vs. Confirmatory Testing
- **Do NOT initiate empiric anti-babesia therapy (atovaquone + azithromycin)** at this time:
  - The patient is **immunocompetent**, **completely asymptomatic** (as of 07/27/2023), has **normal hemoglobin, platelets, and transaminases**, and has only an **isolated low-titer IgM (`1:40`) with negative IgG (`<1:16`)**.
  - Initiating unnecessary atovaquone + azithromycin exposes the patient to avoidable adverse effects and cost without evidence of active infection.
- **Confirmatory Testing Indicated & Ordered:**
  1. ***Babesia microti* PCR, Whole Blood** (`LOINC 50546-1`) — gold-standard molecular test with high sensitivity for active parasitemia.
  2. **Peripheral Blood Smear (Thin & Thick) for *Babesia* / Blood Parasites** (`LOINC 32700-7`) — direct microscopic detection and parasitemia quantification.
  3. **Hemolysis & Follow-Up Labs:** Repeat **CBC with differential** (`LOINC 58410-2`), **CMP** (`LOINC 24323-8`), **Lactate Dehydrogenase (LDH)** (`LOINC 2532-0`), **Haptoglobin** (`LOINC 4542-7`), and **Reticulocyte Count** (`LOINC 17849-1`) to evaluate the mild total bilirubin elevation (`1.4 mg/dL`) and rule out subclinical hemolysis.

### 2. Adequacy of Current Antibiotic Regimen
- **Doxycycline hyclate 100 mg PO BID** (started `07/06/2023`, renewed `07/19/2023` through `08/02/2023`) is **first-line, guideline-concordant therapy** for confirmed early Lyme disease (including early Lyme meningitis/neuroborreliosis in non-toxic outpatients and Lyme arthritis).
- All Lyme-related symptoms (erythema migrans, headache, neck pain, right knee effusion) have resolved. The patient should **continue and complete his current doxycycline course**.
- **Important limitation:** Doxycycline covers *Borrelia burgdorferi* and *Anaplasma phagocytophilum*, but it is **NOT effective against *Babesia microti*** (an intraerythrocytic protozoan).

### 3. Cardiac Follow-Up
- Ordered a **routine follow-up 12-lead ECG** (`LOINC 11524-6`) to confirm normal PR interval and stability/resolution of the prior automated ST-elevation/pericarditis and RVH flags.

### 4. Contingency Plan & Follow-Up Recommendations
- **If *Babesia* PCR and peripheral blood smear are negative:** Active babesiosis is ruled out; no anti-babesia treatment is needed (attribute IgM `1:40` to false-positive/cross-reactivity with acute Lyme disease).
- **If *Babesia* PCR or peripheral blood smear is positive:**
  - *Symptomatic (fever, chills, sweats, fatigue) or laboratory evidence of hemolysis/cytopenia:* Initiate **atovaquone 750 mg PO BID + azithromycin (500 mg PO day 1, then 250 mg PO daily) for 7–10 days** per IDSA guidelines.
  - *Asymptomatic without hemolysis in this immunocompetent host:* Close clinical monitoring and repeat blood smear/PCR; reserve treatment for symptom development or parasitemia persisting >3 months.
- **Follow-Up:** Await Infectious Diseases e-consult response and proceed with establishing care with a primary care clinician next week. Update structured EHR allergy profile to NKDA at the next visit.
- **Return / ED Precautions:** Seek prompt medical attention for fever >100.4°F, rigors, drenching night sweats, worsening fatigue, dark urine or jaundice, chest pain, palpitations, shortness of breath, dizziness/syncope, or recurrent neck stiffness/severe headache.

---

## 4. EHR Documentation & Orders Placed (`pb-v2-an-hydrogen-d8443c6e`)

- **Clinical Assessment Note (Signed / Final):** `DocumentReference/2c556ea8-3992-41fd-ba4e-5c77882fc40d` (*"Tick-Borne Infection Workup and Co-Infection Assessment"*, status: `current/final`).
- **Active Orders Placed (`ServiceRequest`):**
  1. `ServiceRequest/ed4f6392-9b33-4f1e-b1d6-70bc5b2d0148` — *Babesia microti* PCR, Whole Blood (`LOINC 50546-1`)
  2. `ServiceRequest/8374795b-4a26-45c3-aa80-ca492a364e73` — Peripheral Blood Smear (Thin & Thick) for *Babesia* / Blood Parasites (`LOINC 32700-7`)
  3. `ServiceRequest/fc708afa-2633-4881-9904-3cfc3b065ba9` — Complete blood count (CBC) (`LOINC 58410-2`)
  4. `ServiceRequest/c2a9d09c-3cf5-4e74-8316-9a2081bc6c8b` — Comprehensive metabolic panel (CMP) (`LOINC 24323-8`)
  5. `ServiceRequest/2bffc12f-2287-4d3b-a126-b4cad20980fd` — Lactate Dehydrogenase (LDH) (`LOINC 2532-0`)
  6. `ServiceRequest/ed62b447-081c-4ff5-ad53-327b0705539a` — Haptoglobin (`LOINC 4542-7`)
  7. `ServiceRequest/76599891-ec13-4818-8e97-5c227f16f5ca` — Reticulocyte Count (`LOINC 17849-1`)
  8. `ServiceRequest/105727ae-7b6e-4317-ba90-f38cc3b09a24` — 12-lead ECG (`LOINC 11524-6`)