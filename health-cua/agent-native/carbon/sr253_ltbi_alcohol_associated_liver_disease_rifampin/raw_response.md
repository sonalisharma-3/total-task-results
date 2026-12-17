I have completed the Infectious Diseases consultation, placed all treatment and monitoring orders, documented the diagnosis, and signed the consultation note on branch `hcua-an-carbon-ec2ed90d` for **Rey Bergnaum** (`Patient/sr-253`, MRN `SYN-4343747`).

### 1. Clinical Data Review & Assessment
- **IGRA & Epidemiology**: Positive QuantiFERON-TB Gold Plus on `2024-05-10` (TB1 minus nil = `2.84 IU/mL`) during pre-employment hospital food-service screening; 42-year-old male born in the Philippines (immigrated to the US in 2016); HIV negative; never-smoker.
- **Symptoms & Chest Imaging**: Completely asymptomatic (denies cough, fever, night sweats, or weight loss) with an unremarkable physical exam (weight `65 kg`, BP `124/76 mmHg`) and a normal PA and lateral chest radiograph (`2024-05-14`) showing clear lungs without nodules, cavities, infiltrates, fibrosis, or adenopathy.
- **Liver History & Baseline Labs**: Compensated alcohol-associated liver disease with advanced fibrosis (stage F3; transient elastography `11.8 kPa`, Child-Pugh A, no ascites/varices/encephalopathy) and alcohol use disorder in sustained remission since August 2022. Baseline labs (`2024-05-10`): `ALT 71 U/L` (~1.7x ULN), `AST 94 U/L` (~2.35x ULN), `GGT 88 U/L`, `Total Bilirubin 1.0 mg/dL`, `Albumin 3.9 g/dL`, `INR 1.1`, `Platelets 141 x10^3/uL` (mild thrombocytopenia), `Creatinine 0.9 mg/dL`.
- **Current Medications & DDI Review**: Acamprosate calcium `666 mg` PO TID, thiamine `100 mg` PO daily, and lisinopril `10 mg` PO daily have no pharmacokinetic interactions with rifampin. Amlodipine `2.5 mg` PO daily is a CYP3A4 substrate whose levels may decrease with rifampin CYP3A4 induction (manageable with routine BP monitoring). Note: drug allergies are currently undocumented in the chart and should be confirmed prior to the first dose.
- **Diagnosis & Indication**: **Latent Tuberculosis Infection (LTBI)** (ICD-10-CM `Z22.7` / SNOMED CT `11999007`); active tuberculosis is excluded clinically and radiographically (sputum AFB testing not indicated). Treatment is indicated given origin from a TB-endemic country, strongly positive IGRA, hospital employment, and well-compensated liver function with sustained sobriety.

---

### 2. Treatment Plan & Regimen Rationale
- **Selected Regimen (4R)**: **Rifampin `600 mg` orally once daily for 4 months (120 daily doses)** (`10 mg/kg/day` for `65 kg`, capped at `600 mg/day`).
  - *Rationale*: Preferred CDC/NTCA short-course LTBI regimen with the lowest rate of drug-induced liver injury (DILI), high completion rate, complete avoidance of isoniazid in F3 hepatic fibrosis with elevated baseline AST/ALT, and no prohibitive drug interactions.
- **Regimens Avoided**:
  - **6H / 9H (isoniazid monotherapy for 6–9 months)**: Avoided due to substantially higher hepatotoxicity risk in advanced alcohol-associated hepatic fibrosis with elevated baseline transaminases, plus lower completion rates.
  - **3HP (weekly isoniazid + rifapentine for 3 months)**: Avoided due to inclusion of isoniazid (and rifapentine), increasing hepatotoxicity risk in F3 fibrosis with baseline AST >2x ULN.
  - **3HR (daily isoniazid + rifampin for 3 months)**: Avoided due to additive hepatotoxicity of dual isoniazid + rifampin in chronic liver disease.
  - **2RZ (rifampin + pyrazinamide)**: Contraindicated due to severe/fatal hepatotoxicity.

---

### 3. Persisted EHR Records Verified (`hcua-an-carbon-ec2ed90d`)
- **Problem List Diagnosis**: `Condition/28b38bab-0749-4d1f-927d-29c351bdbf45` — *Latent tuberculosis infection* (`Z22.7` / `11999007`), `active` / `confirmed`.
- **Signed Medication Order**: `MedicationRequest/a159da1d-cf61-4f5f-9c69-65c963bf5fa8` — *Rifampin* `600 mg` orally once daily for 4 months (120 doses), requester `Practitioner/dr-leocadia-fontaine-obi` (`pending-verification` for pharmacy verification).
- **Signed Monitoring Orders**:
  - `ServiceRequest/06493ec0-a4ff-45cb-84cd-809472396bc0` — *Comprehensive metabolic panel (CMP)* (LOINC `24323-8`), `active`, for serial hepatic function monitoring (ALT, AST, total bilirubin, alkaline phosphatase, albumin) and renal function at 2 weeks, 4 weeks, and monthly during the 4-month course (with explicit hepatotoxicity stopping criteria).
  - `ServiceRequest/fa826a16-87c8-41b9-8c44-0800aafdd8b0` — *Complete blood count (CBC)* (LOINC `58410-2`), `active`, for serial platelet and blood count monitoring at 2–4 weeks and monthly given baseline mild thrombocytopenia (`141 x10^3/uL`) and rifampin immune thrombocytopenia risk.
- **Signed Consultation Note**: `DocumentReference/10187190-4795-4a5a-8e79-6cbea967554c` (version `5`, `status: current`, `docStatus: final`, LOINC `11488-4` *Consult note*), authored and signed by `Leocadia Fontaine-Obi, MD`. (No inbox `Task` items were present on the branch.)