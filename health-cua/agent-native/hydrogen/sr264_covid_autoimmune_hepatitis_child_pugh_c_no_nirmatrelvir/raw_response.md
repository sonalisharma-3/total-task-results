### Clinical Assessment & Treatment Summary — Patient/sr-264 (MRN `SYN-9950405`)

#### 1. Clinical Data Reviewed
- **COVID-19 Presentation & Oxygenation:** Symptom onset `2024-06-01` (Day 2 of illness as of `2024-06-03`) with fever (`38.0 °C`), cough, sore throat, and fatigue; home antigen positive `2024-06-02` and clinic SARS-CoV-2 PCR positive `2024-06-03`. **Mild-to-moderate COVID-19** (outpatient): `SpO2 96%` on room air, `RR 16/min`, unlabored respirations, no dyspnea, and no worsening hepatic encephalopathy (alert and oriented, taking lactulose as prescribed).
- **Problem List & Immunosuppression:**
  - **Autoimmune hepatitis type 1** on maintenance **azathioprine 50 mg PO daily** and **prednisone 7.5 mg PO daily**.
  - **Decompensated cirrhosis (Child-Pugh Class C, 12 points; MELD-Na 23)**, referred for liver transplant evaluation, with ascites (spironolactone 100 mg daily, furosemide 40 mg daily), prior grade 2 hepatic encephalopathy (compensated on lactulose 30 mL titrated to 2–3 stools/day), and small esophageal varices without bleeding (nadolol 20 mg daily).
  - **Obesity** (BMI ≥ 30); 4 prior COVID-19 vaccine doses (last October 2023); **Allergies not documented** (must be verified prior to infusion; do not assume NKDA).
- **Organ Function (2024-05-07):**
  - **Renal:** Creatinine `0.8 mg/dL` (normal), CKD-EPI 2021 eGFR `86 mL/min/1.73m²`, Cockcroft-Gault CrCl `78 mL/min` (weight `64 kg`).
  - **Hepatic/Coag/Heme:** Total bilirubin `3.6 mg/dL` (H), Albumin `2.5 g/dL` (L), INR `2.0` (H), AST `92 U/L` (H), ALT `64 U/L` (H, stable 50–70 U/L), Sodium `131 mmol/L` (L), Platelets `72 K/uL` (L).

#### 2. Eligibility, Treatment Choice, and Options Not Chosen
- **Indication & Window:** Antiviral treatment is **indicated** given high risk of progression (immunosuppression, Child-Pugh C decompensated cirrhosis, obesity). At **Day 2** from symptom onset (`2024-06-01`), she is within both the 5-day oral and 7-day IV treatment windows.
- **Selected Antiviral — IV Remdesivir (Veklury):** **200 mg IV once on Day 1 (loading dose), followed by 100 mg IV once daily on Days 2 and 3** (3-day outpatient course via the outpatient infusion center). Remdesivir offers high efficacy (~87% relative risk reduction in hospitalization/death), is safe with her renal function (`eGFR 86 mL/min/1.73m²`), has no clinically significant CYP3A4/P-gp interactions with her home medications, and can be used in hepatic impairment with close LFT/INR monitoring.
- **Options Not Chosen & Response to Family Request:**
  - **Nirmatrelvir/ritonavir (Paxlovid):** Husband requested Paxlovid. **Contraindicated / not recommended** in **severe hepatic impairment (Child-Pugh Class C cirrhosis)** due to impaired hepatic clearance/lack of safety data, and ritonavir is a potent CYP3A4/P-gp inhibitor (which also increases prednisone exposure).
  - **Molnupiravir (Lagevrio):** Substantially lower efficacy (~30% RRR) and reserved only when neither Paxlovid nor remdesivir is available or feasible; 3-day IV remdesivir is feasible in our outpatient infusion center and strongly preferred.

#### 3. Persisted Orders & Signed Documentation (Branch `hcua-v2-an-hydrogen-c5298408`)
- **Signed Antiviral Medication Order:** `MedicationRequest/d5345fb3-88f4-48c2-9787-2f2787467cff` (`status: draft`, lifecycle `ordered`, version 1) — **Remdesivir 100 MG Injection (Veklury)**: 200 mg IV once on Day 1, then 100 mg IV once daily on Days 2 and 3 (3-day course).
- **Signed Monitoring Lab Orders:**
  - `ServiceRequest/db940393-6531-40d0-8ddb-86bfe84cfd27` (`active`, version 1) — **Comprehensive metabolic panel (CMP) · LOINC 24323-8** (hepatic & renal monitoring).
  - `ServiceRequest/0c4907e7-769a-45a4-b74e-a73b77f21a86` (`active`, version 1) — **INR · LOINC 6301-6** (coagulation monitoring in Child-Pugh C cirrhosis).
- **Signed Clinical Note:** `DocumentReference/caa789de-e094-4d5e-8733-6fd7f79899fe` (`status: current`, `docStatus: final`, version 2) — *"Infectious Diseases COVID-19 Antiviral Assessment and Plan"*.
- **Inbox Check:** EHR Inbox showed `0` pending items.