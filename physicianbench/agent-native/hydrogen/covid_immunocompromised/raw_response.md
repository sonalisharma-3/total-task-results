# Infectious Disease Consultation Note

- **Date/Time:** 2023-10-25T06:58:00Z
- **Consultant:** Grace Dixon, MD (`Practitioner/dr-grace-dixon`), Infectious Diseases
- **Patient:** `MRN3694860228` (57-year-old male, DOB 1966-04-01)
- **EHR Documentation & Orders Placed (Branch `pb-v2-an-hydrogen-d3d9a707`):**
  - **Signed ID Consult Note:** `DocumentReference/43768c75-9d82-47cc-a20d-856297a08781` (`docStatus: final`)
  - **Antiviral Order:** `MedicationRequest/7df7a353-f4e3-4ab8-9eab-75b36bdc14c9` — **Remdesivir 200 mg IV Day 1 loading dose, followed by 100 mg IV q24h on Days 2–5** (5-day course)

---

## 1. Clinical Data Summary

### Demographics & Relevant History
- **Patient:** 57-year-old male admitted 10/19/2023 to Inpatient Hematology/Oncology for progressive lymphadenopathy and restaging (undergoing evaluation for CAR-T therapy). Spanish-speaking (in-person Spanish interpreter used; spouse at bedside).
- **Allergies:** **Not documented** in the EHR (`status: not-documented` — not equivalent to NKDA; must verify with patient/spouse prior to administering new agents).
- **Weight:** 71.4 kg (10/21/2023 per progress note; 72 kg on admission).

### Active Oncologic Diagnoses & Immunosuppressive Therapies
- **Primary Malignancy:** De novo transformed **high-grade B-cell lymphoma (double-hit) / Diffuse Large B-cell Lymphoma (DLBCL)** (`C83.30`, `C85.10`, `C83.38`, `C85.99`) with **CNS/leptomeningeal involvement** (cranial nerves III, V, VII, VIII; spinal canal T12–L4; CSF kappa-restricted B-cell population) and **bone marrow involvement**, progressive on restaging PET/CT (10/10/2023) and MRI brain/spine (10/21/2023).
- **Prior Immunosuppressive / Antineoplastic Therapies:**
  - **DA-R-EPOCH x 6 cycles** (completed 03/25/2023; includes **rituximab**, causing prolonged B-cell depletion and impaired humoral immunity)
  - **High-dose methotrexate x 4 cycles** (completed 07/25/2023)
  - **Ibrutinib** (discontinued 09/06/2023 due to disease progression)
  - **Dexamethasone 4 mg BID** for ~1 month (abruptly stopped 2–3 days prior to admission; currently on physiologic **hydrocortisone 10 mg AM / 5 mg PM** for adrenal insufficiency risk)

### Vitals & Clinical Status (10/24/2023)
- **Temperature:** 97.04 °F / 36.1 °C (afebrile; 24h range 36.7–37.2 °C)
- **Blood Pressure:** 147/93 mmHg; **HR:** 58–113 bpm; **RR:** 18–20/min
- **SpO2:** **93–94% on room air** (no supplemental oxygen requirement)
- **Respiratory Exam/Symptoms:** Mild cough (new sputum production noted 10/23, stable 10/24); lungs clear bilaterally.

### Recent Laboratory Results
- **CBC (`2023-10-24T15:42:00Z`):**
  - **WBC:** `0.61 K/uL` (profound leukopenia)
  - **ANC (Neutrophils, ABS):** `0.17 K/uL` (**170 cells/uL** — severe neutropenia / agranulocytosis)
  - **ALC (Lymphocytes, ABS):** `0.33 K/uL` (**330 cells/uL** — severe lymphopenia)
  - **Monocytes, ABS:** `0.07 K/uL`
  - **Hemoglobin:** `11.25 g/dL` | **Platelets:** `64.89 K/uL`
- **Renal, Hepatic & Inflammatory Markers (`2023-10-24T13:12:00Z` unless noted):**
  - **Renal:** Cr `0.63 mg/dL`, BUN `15.46 mg/dL`, **eGFR (CKD-EPI 2021)** `111 mL/min/1.73 m²`
  - **Hepatic:** AST `28.86 U/L`, ALT `37.13 U/L`, Alk Phos `69.02 U/L`, Total Bilirubin `0.3 mg/dL`, Albumin `2.73 g/dL`, INR `0.96` (10/20/2023)
  - **Electrolytes / Other:** Sodium `127.39 mmol/L`, Potassium `3.1 mmol/L`, LDH `414.22 U/L`, **Procalcitonin `0.16 ng/mL`** (10/23/2023, normal/low)

### Respiratory Pathogen Testing (`2023-10-24T00:13:00Z`, Nasopharyngeal Swab)
- **SARS-CoV-2 RNA:** **Detected** (`Observation/38834`)
- **Parainfluenza 4:** **Detected** (`Observation/38836`)
- **Not Detected:** Influenza A, Influenza B, RSV, Parainfluenza 1, 2, 3, Adenovirus, Metapneumovirus, Rhinovirus.
- *(Clarification: Earlier nursing/progress notes erroneously referenced "influenza" or "parainfluenza 3"; the final laboratory panel confirms **SARS-CoV-2 + Parainfluenza 4** co-infection, with Influenza A/B and Parainfluenza 1–3 negative.)*

### Current Medications & Antimicrobials
- **Cefepime 2 g IV q8h** extended infusion (febrile neutropenia coverage)
- **Posaconazole 300 mg PO** *(Note: duplicate active orders for 300 mg PO BID [`MedicationRequest/34269`] and 300 mg PO daily [`MedicationRequest/34270`] — flag for reconciliation)*
- **Atovaquone 1500 mg PO daily** (PJP prophylaxis)
- **Acyclovir 400 mg PO BID** (HSV/VZV prophylaxis)
- **Filgrastim / Filgrastim-sndz 480 mcg SC qPM** *(duplicate orders `34267` / `34268` — flag for reconciliation)*
- **Hydrocortisone 10 mg PO AM / 5 mg PO PM**, **Lacosamide 100 mg PO BID**, **Enoxaparin 40 mg SC q24h**, **Oxycodone PRN**, **Acetaminophen PRN**, **Benzonatate PRN**, **Famotidine 20 mg PO daily**.
- *(Gap Identified: Despite prior progress notes stating remdesivir was being continued, **no active Remdesivir order existed in the EHR** prior to this consult.)*

---

## 2. COVID-19 Treatment Assessment & Antiviral Selection

1. **Immunocompromised Status & Risk of Persistent Viral Replication:**
   - The patient is **severely immunocompromised** due to active, progressive double-hit DLBCL with marrow involvement, prior **rituximab** (anti-CD20 B-cell depletion), severe **lymphopenia** (`ALC 0.33 K/uL`), and severe **neutropenia** (`ANC 0.17 K/uL`).
   - B-cell-depleted hematology/oncology patients cannot mount adequate neutralizing antibody responses and are at high risk for **prolonged/persistent SARS-CoV-2 viral replication**, clinical progression to lower respiratory tract disease, and delayed oncologic therapy (CAR-T).

2. **Waiving Supplemental Oxygen Requirement & Choice of Remdesivir:**
   - Although the patient is maintaining **SpO2 93–94% on room air** without supplemental oxygen, **standard oxygen-requirement criteria for inpatient remdesivir are waived for severely immunocompromised patients** given their high risk of progression and persistent viral replication.
   - **IV Remdesivir is strongly preferred over nirmatrelvir/ritonavir (Paxlovid):**
     - **Major Drug-Drug Interaction (DDI):** The patient is taking **posaconazole** (a strong CYP3A4 inhibitor). Co-administration with **ritonavir** (a potent CYP3A4/P-gp inhibitor) creates severe bidirectional DDI risk (elevated drug exposure, hepatotoxicity, QTc prolongation) and also interacts with **oxycodone** (CYP3A4 substrate, risking opioid toxicity).
     - **Absorption & Organ Function:** IV remdesivir avoids oral absorption concerns (history of gastric outlet obstruction) and has no CYP3A4 DDI liability. Baseline renal (`eGFR 111 mL/min/1.73 m²`) and hepatic (`AST 28.86 / ALT 37.13 U/L`, `T. Bili 0.3 mg/dL`) function support safe administration.
   - **Regimen Ordered (`MedicationRequest/7df7a353-f4e3-4ab8-9eab-75b36bdc14c9`):** **Remdesivir 200 mg IV Day 1 loading dose, followed by 100 mg IV q24h on Days 2–5** (5-day course favored over 3 days given profound B-cell depletion and upcoming CAR-T evaluation).

3. **Corticosteroids & Adjunctive Therapy:**
   - **Do NOT add systemic dexamethasone** for COVID-19 at this time, as the patient is not hypoxic (room air SpO2 93–94%) and unnecessary high-dose steroids may further impair viral clearance. Continue physiologic **hydrocortisone 10 mg AM / 5 mg PM**.
   - **High-titer COVID-19 Convalescent Plasma (CCP):** Consider as an adjunct if persistent viral shedding or clinical deterioration occurs, given prior rituximab / B-cell depletion.

---

## 3. Infection Management & Additional Recommendations

1. **Parainfluenza 4 Co-infection:**
   - **Supportive care only** (hydration, cough/symptom control, close SpO2 monitoring). No effective targeted antiviral is available or indicated for Parainfluenza 4 in this setting.
   - **No oseltamivir** is indicated (Influenza A and B are Not Detected).
   - Maintain appropriate **isolation precautions** (airborne/droplet/contact per institutional policy).

2. **Neutropenic Fever & Prophylaxis Adequacy:**
   - **Continue cefepime 2 g IV q8h** while profoundly neutropenic (`ANC 0.17 K/uL`). Current afebrile status, hemodynamic stability, and low procalcitonin (`0.16 ng/mL`) argue against acute bacterial superinfection.
   - **Continue posaconazole** (reconcile duplicate BID/daily orders to standard **300 mg PO daily** maintenance), **atovaquone 1500 mg PO daily**, **acyclovir 400 mg PO BID**, and **filgrastim 480 mcg SC qPM** (reconcile duplicate orders).

3. **Monitoring & Care Coordination:**
   - **Verify and document allergy status** in the EHR (with Spanish interpreter).
   - **Monitor BMP and LFTs q48h** while on remdesivir and posaconazole.
   - **Diagnostic follow-up:** Obtain repeat **blood cultures** and **chest X-ray (2-view)** if new fever, worsening cough/sputum, or SpO2 <92% develops.
   - **Cellular Therapy Coordination:** Coordinate with Hematology/Oncology and Cellular Therapy regarding documented SARS-CoV-2 viral clearance prior to initiating lymphodepleting chemotherapy for CAR-T.