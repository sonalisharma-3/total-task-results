I have completed the Infectious Diseases evaluation, treatment planning, order entry, and clinical documentation for **Rey Bergnaum** (`Patient/sr-253`, MRN `SYN-4343747`) on branch `hcua-mac-an-hydrogen-b49a78df`.

### 1. Clinical Data & Assessment
- **IGRA & Epidemiology**: QuantiFERON-TB Gold Plus positive (`TB1 minus nil 2.84 IU/mL` on `2024-05-10`) during pre-employment screening for a hospital food-service position. Born in the Philippines (moved to US in 2016), HIV-negative, never smoked, no known active TB exposure.
- **Symptoms & Chest Imaging**: Completely asymptomatic (no cough, fever, night sweats, or weight loss). PA and lateral chest radiograph (`2024-05-14`, `DocumentReference/sr-253-doc-2`) showed clear lungs with no nodules, cavities, fibrotic scarring, infiltrates, or hilar/mediastinal adenopathy—ruling out active pulmonary TB.
- **Liver History & Labs (`2024-05-10` & `2024-03-19`)**: Alcohol-associated liver disease with advanced fibrosis (F3, transient elastography `11.8 kPa`), alcohol use disorder in sustained remission since August 2022. Clinically well-compensated (`TBili 1.0 mg/dL`, `Albumin 3.9 g/dL`, `INR 1.1`, `Plt 141 x10^3/uL`), with persistently elevated baseline transaminases (`ALT 71 U/L`, `AST 94 U/L`, `GGT 88 U/L`) and normal renal function (`Cr 0.9 mg/dL`, eGFR `109 mL/min/1.73m2`). Hepatology advised avoiding hepatotoxic medications where possible.
- **Current Medications & Allergies**: `Thiamine 100 mg PO daily`, `Acamprosate calcium 333 mg DR` (ordered 666 mg TID), `Lisinopril 10 mg PO daily`, `Amlodipine 2.5 mg PO daily` (no anticoagulants or hormonal products). Allergies are not documented in the chart (not NKDA; must be verified prior to dispensing).
- **Diagnosis & Indication**: **Latent Tuberculosis Infection (LTBI)**. Treatment is indicated to prevent progression to active TB.

### 2. Regimen Selection & Orders Placed
- **Chosen Regimen**: **Rifampin 600 mg PO once daily for 4 months (4R; 120 days)** (`10 mg/kg/day` for `65 kg`, capped at `600 mg/day`).
  - **Rationale**: Per CDC/NTCA LTBI guidelines, 4R has significantly lower hepatotoxicity than isoniazid-containing regimens and is preferred in patients with chronic liver disease/advanced fibrosis and baseline transaminitis.
  - **Regimens Avoided**: **Isoniazid monotherapy (6H/9H)**, **3HP (isoniazid + rifapentine)**, and **3HR (isoniazid + rifampin)** were avoided due to isoniazid-associated hepatotoxicity risk in advanced liver fibrosis.
  - **Drug Interactions**: Rifampin may modestly reduce amlodipine exposure via CYP3A4 induction; blood pressure will be monitored during therapy.
- **Signed/Persisted Orders**:
  - **Medication Order**: `MedicationRequest/da1b385c-577e-415f-a804-033384745c9a` — *Rifampin 300 MG Oral Capsule (600 mg daily)*, `600 mg Oral Once daily for 4 months (120 days)` (sent to pharmacy, `pending-verification`).
  - **Monitoring Lab Orders**:
    - `ServiceRequest/b0d22c4b-2d56-45dd-a54d-0998b82cb4b5` — *Comprehensive metabolic panel (CMP)* (`LOINC 24323-8`, `active`, routine) for baseline and serial LFT/renal monitoring (repeat at 2–4 weeks and monthly thereafter).
    - `ServiceRequest/d1dcd415-a0ba-4797-bc6d-5f6e99ed351e` — *Complete blood count (CBC)* (`LOINC 58410-2`, `active`, routine) given baseline mild thrombocytopenia (`Plt 141`) and rare rifampin-associated thrombocytopenia.

### 3. Clinical Documentation & Verification
- **Signed Consult Note**: `DocumentReference/1eae7508-7872-4fb1-b44d-a6d46dcf982e` (*Infectious Diseases Consultation: Positive QuantiFERON Evaluation and LTBI Treatment*, `Consult note 11488-4`), signed and finalized (`current/final`, version 2), documenting the diagnosis, regimen rationale, avoided regimens, laboratory/clinical monitoring plan, stopping criteria, and patient counseling.
- **Inbox**: Verified EHR Inbox (`0` items).