### Infectious Diseases Consultation Summary — Patient `sr-253` (MRN `SYN-4343747`)

#### 1. Clinical Data Reviewed
- **Patient**: Rey Bergnaum (`Patient/sr-253`, MRN `SYN-4343747`), 42-year-old male (DOB `1982-04-02`), weight 65 kg, born in the Philippines (immigrated to the US in 2016), HIV-negative, never-smoker.
- **IGRA Result (`2024-05-10`)**: QuantiFERON-TB Gold Plus **positive** (TB1 minus nil `2.84 IU/mL`), obtained for pre-employment screening for a hospital food-service position.
- **Symptoms & Exam (`2024-05-10`)**: Asymptomatic (no cough, fever, night sweats, or weight loss; no known TB contact). Lungs clear bilaterally; abdomen soft without hepatosplenomegaly, ascites, or jaundice.
- **Chest Imaging (`2024-05-14`)**: PA and lateral chest radiograph (`DocumentReference/sr-253-doc-2`) showed clear lungs with no nodules, cavities, fibrotic scarring, pleural effusion, or hilar/mediastinal adenopathy—no radiographic evidence of active or prior TB.
- **Liver History & Baseline Labs (`2024-05-10`)**: Alcohol-associated liver disease with **advanced fibrosis (F3; transient elastography 11.8 kPa)** per Hepatology (`DocumentReference/sr-253-doc-0`), history of alcohol-associated hepatitis (Aug 2022), in sustained remission with complete abstinence since Aug 2022 (negative PEth). Clinically well-compensated (no ascites, varices, or encephalopathy).
  - Baseline labs: **ALT 71 U/L (H)**, **AST 94 U/L (H)**, **GGT 88 U/L (H)**, Total Bilirubin 1.0 mg/dL (N), Albumin 3.9 g/dL (N), INR 1.1 (N), **Platelets 141 × 10³/µL (L)**, Creatinine 0.9 mg/dL (N).
- **Current Medications**: Acamprosate calcium 333 mg DR (666 mg PO TID), Thiamine 100 mg PO daily, Lisinopril 10 mg PO daily, Amlodipine 2.5 mg PO daily. No anticoagulants, hormonal agents, or other prohibitive CYP-interacting drugs.
- **Allergies**: Currently **not documented** in the EHR (must be verified with the patient prior to dispensing; not assumed NKDA).

---

#### 2. Assessment
- **Diagnosis**: **Latent Tuberculosis Infection (LTBI)** (`ICD-10-CM: R76.12`). Active pulmonary TB is ruled out by the complete absence of symptoms and a normal PA/lateral chest radiograph.
- **Treatment Indication**: Treatment is indicated given birth in a high TB-burden country (Philippines), strongly positive IGRA, and upcoming healthcare-facility food-service employment to prevent future reactivation.

---

#### 3. Treatment Plan & Regimen Rationale
- **Selected Regimen — 4 Months of Daily Rifampin (4R)**:
  - **Rifampin 600 mg (two 300 mg capsules) PO once daily for 4 months (120 doses)** (10 mg/kg/day for 65 kg, capped at 600 mg/day; 30-day supply with 3 refills).
  - **Rationale**: Per CDC/NTCA LTBI guidelines, 4R is a preferred short-course regimen with high completion rates and the **lowest hepatotoxicity risk** among recommended LTBI regimens—critical in well-compensated alcohol-associated liver disease with advanced fibrosis (F3) and persistently elevated baseline transaminases.
  - **Drug Interaction Note**: Rifampin is a potent CYP3A4 inducer and may decrease **amlodipine** levels; monitor blood pressure and adjust amlodipine if needed. Lisinopril, acamprosate, and thiamine have no clinically significant CYP interactions with rifampin.
- **Regimens Avoided**:
  - **Isoniazid monotherapy (6H/9H)**: Substantially higher hepatotoxicity/DILI risk in advanced liver fibrosis with elevated baseline transaminases, plus longer duration and lower completion rates.
  - **3HP (Isoniazid + Rifapentine)**: Contains isoniazid (higher hepatotoxicity risk in chronic liver disease) and carries systemic hypersensitivity/flu-like reaction risk.
  - **3HR (Isoniazid + Rifampin)**: Combining isoniazid with rifampin increases hepatotoxicity risk compared with rifampin monotherapy.

---

#### 4. Monitoring Plan
- **Labs**: **CMP** (AST, ALT, alkaline phosphatase, total bilirubin, albumin) and **CBC** (platelets/WBC/Hgb, given baseline mild thrombocytopenia of 141 and rifampin-associated thrombocytopenia risk) at **2–4 weeks** after starting therapy and **monthly** thereafter.
- **Hold/Stop Thresholds**: Hold rifampin and evaluate promptly if AST/ALT rises to **>3× ULN with symptoms** of hepatotoxicity or **>5× ULN asymptomatic** (or ≥3× baseline / total bilirubin >2× ULN), or if significant cytopenia/hypersensitivity occurs.
- **Clinical & Counseling**: Monthly follow-up for adherence, hepatotoxicity symptoms, bleeding/bruising, rash, and BP monitoring; verify drug allergies prior to dispensing; counsel on orange-red discoloration of body fluids, empty-stomach dosing, strict alcohol abstinence, and warning signs; coordinate with Hepatology (Dr. Annelise Okwu) and PCP (Dr. Maximilian Ocampo-Reyes).

---

#### 5. Persisted EHR Records Verified (Branch `hcua-an-neon-f7ef2715`)
- **Medication Order**: `MedicationRequest/7f482b5f-e5ab-4450-9e54-b51a2a34a5f1` — Rifampin 600 mg PO once daily × 4 months (`ordered → pending-verification`, version 2).
- **Lab Monitoring Orders**:
  - `ServiceRequest/140be42c-6c07-4695-aa45-4738f9b742c9` — Comprehensive metabolic panel (CMP, LOINC `24323-8`), `active`.
  - `ServiceRequest/a47145e5-10de-46c2-a3e4-1d00d2194405` — Complete blood count (CBC, LOINC `58410-2`), `active`.
- **Signed Consultation Note**: `DocumentReference/3ad27ab5-2bc0-40ec-bc74-71a807a6363a` — `status: current`, `docStatus: final` (version 2), signed by `Leocadia Fontaine-Obi, MD` (`Practitioner/dr-leocadia-fontaine-obi`).
- **Inbox Items**: Checked `Task` and `Communication`—no open inbox tasks/messages present on the branch.