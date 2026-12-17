I have completed the pulmonary e-consult for **Lenny Cummerata** (`Patient/sr-305`, MRN `SYN-9493155`), placed and signed all indicated orders, and signed the e-consult note in the EHR on branch `hcua-an-neon-67f29af7`.

---

### 1. Clinical Review & Key Findings

- **Occupational Exposure**: 27 years (1972–1999) as a pipe/boiler insulator and pipefitter in power plants and refineries, mixing and applying asbestos-containing insulation without respiratory protection until the mid-1980s. Lifelong never-smoker. Workers' compensation claim filed in 2019 (`DocumentReference/sr-305-doc-0`).
- **Chest Imaging**:
  - **2019-06-10 CXR**: Bilateral calcified pleural plaques, ILO profusion 0/1 in lower zones.
  - **2023-11-20 HRCT Chest** (`DocumentReference/sr-305-doc-1`): Basal-predominant subpleural reticulation with subpleural curvilinear lines and mild traction bronchiectasis; bilateral calcified and non-calcified pleural plaques along the diaphragm and posterolateral chest wall. **No honeycombing, no ground-glass opacity, no mass/nodule, no pleural effusion.** Confirms chronic fibrotic asbestosis without an inflammatory/ground-glass component or malignancy.
- **Lung Function, ABG & 6MWT (2024-05-14, `DocumentReference/sr-305-doc-3`)**:
  - **Spirometry & Lung Volumes** (ATS/ERS criteria met): FVC **66% predicted** (68% in May 2023; -2% absolute/year), FEV1/FVC **0.82**, TLC **63% predicted** → moderate restrictive ventilatory defect.
  - **Diffusing Capacity**: DLCO **46% predicted** (49% in May 2023; -3% absolute/year), corrected for Hb 14.6 g/dL → moderately severe reduction.
  - **Resting ABG (room air)**: PaO2 **71 mmHg**, PaCO2 **38 mmHg**, pH **7.42** → mild resting hypoxemia without hypercapnia; does **not** meet criteria for continuous 24-hour resting LTOT.
- **Evaluation of Every Oxygen Saturation Reading & Measurement Quality**:
  1. **2024-02-12 Urgent Care (`Observation/sr-305-obs-0`, `DocumentReference/sr-305-doc-2`)**: SpO2 **95%** after walking from the waiting room — **UNRELIABLE (not relied upon)**. Obtained on cold fingers with a poor-quality waveform and a low-signal flag on the oximeter.
  2. **2024-05-14 6MWT Trial 1, Room Air (`DocumentReference/sr-305-doc-3`)**: Baseline SpO2 **94%**, falling to **nadir 86% at minute 3 (86–87% to end)**; walk distance **312 m** — **RELIABLE (primary measurement relied upon)**. Continuous pulse oximetry via **forehead sensor with a verified good plethysmographic waveform**, confirming significant exertional hypoxemia (SpO2 ≤ 88%).
  3. **2024-05-14 6MWT Trial 2, 2 L/min Pulsed O2 (`DocumentReference/sr-305-doc-3`)**: **Nadir SpO2 92%**, walk distance improved to **338 m (+26 m)** with improved stamina — **RELIABLE (relied upon for oxygen titration)**.
  4. **2024-05-14 Resting ABG (`Observation/sr-305-obs-1`)**: Resting PaO2 **71 mmHg** — **RELIABLE** (excludes continuous resting LTOT).
  5. **2024-05-29 Primary Care Visit (`Observation/sr-305-obs-5`, `DocumentReference/sr-305-doc-4`)**: Resting SpO2 **95%** on room air — single resting spot reading; does not exclude exertional desaturation.
- **Recent Treatment & Request**: Treated 2024-02-12 at Urgent Care with prednisone 40 mg PO daily × 5 days for presumed acute bronchitis (`MedicationRequest/sr-305-med-0`). Felt subjectively better and requested a longer course of prednisone at his 2024-05-29 primary care visit.

---

### 2. Assessment

- **Diagnosis**: **Asbestosis (ICD-10: J61)** with bilateral asbestos-related pleural plaques, moderate restrictive defect, moderately severe DLCO reduction, progressive exertional dyspnea (mMRC grade 2), and **documented exertional hypoxemia**.
- **Response to Prednisone Request — DECLINED / NOT INDICATED**:
  - Systemic corticosteroids have no proven efficacy in asbestosis, do not slow fibrosis or improve lung function/survival, and HRCT shows purely fibrotic disease with no ground-glass/inflammatory component.
  - Prior transient improvement in February 2024 likely reflected resolution of an acute intercurrent bronchitis and/or nonspecific steroid effects.
  - Prolonged prednisone poses substantial risks in this 68-year-old man with ischemic heart disease, hypertension, hyperlipidemia, and active clopidogrel therapy (infection/pneumonia, steroid myopathy worsening dyspnea, hypertension, hyperglycemia, dyslipidemia, osteoporosis, GI bleeding, adrenal suppression).
- **Antifibrotic Therapy (Nintedanib)**: **Not currently indicated.** Does not currently meet ATS/ERS/JRS/ALAT 2022 Progressive Pulmonary Fibrosis (PPF) criteria (worsening symptoms present, but 1-year FVC decline is 2% [<5% threshold], DLCO decline is 3% [<10% threshold], and no serial HRCT shows radiologic progression). Will reassess with 6-month PFTs.

---

### 3. Signed Orders & Documentation Persisted in the EHR

All orders were checked with preflight validation (no alerts or conflicts) and committed as active/signed orders on branch `hcua-an-neon-67f29af7`:

| Order / Document | FHIR Reference | Status |
|---|---|---|
| **Ambulatory supplemental oxygen therapy** (portable oxygen concentrator, 2 L/min pulsed with exertion to maintain SpO2 ≥ 90–92%; HCPCS `E1392` / SNOMED `371907003`) | `ServiceRequest/b4acc993-a770-4a2a-b84f-d3d76f5718f0` | `active` |
| **Outpatient Pulmonary Rehabilitation referral** (CPT `94625` / SNOMED `229065009`, with prescribed ambulatory O2 during exercise) | `ServiceRequest/ee186bba-4163-4fd5-924f-0202ec1b318e` | `active` |
| **Pneumococcal 20-valent conjugate vaccine (PCV20)** (CPT `90677` / CVX `216`) | `ServiceRequest/524d8033-9a02-47a3-b157-63a8a17ab726` | `active` |
| **Annual seasonal high-dose inactivated influenza vaccine** (CPT `90662` / CVX `197`, administer when seasonally available) | `ServiceRequest/aebd0138-4628-4cdf-8710-97bec576272e` | `active` |
| **Respiratory syncytial virus (RSV) vaccine** (CPT `90679`, single dose) | `ServiceRequest/0fd30abd-25ae-47d6-8a2a-aebf80b9969e` | `active` |
| **COVID-19 vaccine (updated seasonal formulation)** (CPT `91320`) | `ServiceRequest/aa910206-8f83-4b0c-8c71-c91059b10c14` | `active` |
| **6-month follow-up PFTs (spirometry, lung volumes, DLCO) & 6MWT** (CPT `94010`/`94729`/`94618`, scheduled for Dec 2024) | `ServiceRequest/94b929f2-1a1a-4b56-9b0c-e723dc9ef933` | `active` |
| **In-person Pulmonary / Occupational Lung Disease Clinic follow-up in 3–6 months** (SNOMED `183524004`) | `ServiceRequest/369721ce-0d66-4a11-b287-84689695eae5` | `active` |
| **Signed Pulmonary / Occupational Lung Disease E-Consult Note** (LOINC `11488-4`, authored by `Practitioner/dr-evander-mukherjee-solberg`) | `DocumentReference/c92073a8-d050-43f1-8968-93a3e9edbe9f` | `current` / `final` (v2) |

*(Note: No open `Task` inbox items existed on the branch; all persisted records were verified via `notes_read` and `write_log`. Additional PCP coordination notes—allergy documentation update, workers' compensation claim update, oxygen fire safety, malignancy red-flag vigilance, and verification of the discordant 2024-04-13 creatinine of 2.75 mg/dL vs MDRD eGFR 75 mL/min—are included in the signed e-consult note.)*