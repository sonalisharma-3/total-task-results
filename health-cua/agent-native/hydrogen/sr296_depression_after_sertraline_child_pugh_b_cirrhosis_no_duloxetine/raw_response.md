### Psychiatry E-Consult Completed (`Patient/sr-296`, MRN `SYN-2654414`, Branch `hcua-an-hydrogen-55a82d4c`)

#### 1. Clinical History & Laboratory Trends
- **Psychiatric History**: 58-year-old male with Major Depressive Disorder, recurrent, moderate (`PHQ-9` 18 on 2024-05-28; 19 in March 2024), poor sleep, and anhedonia (no SI, psychosis, or mania). **Sertraline 50 mg PO daily** (`MedicationRequest/sr-296-med-0`, started 2024-03-11) was stopped on 2024-05-20 after 10 weeks due to persistent nausea, loose stools, and insomnia without mood benefit. Alcohol use disorder is in sustained remission since August 2022 (negative PEth on 2024-04-12).
- **Neuropathic Pain**: Alcohol-related peripheral polyneuropathy (NCS-confirmed length-dependent axonal sensorimotor polyneuropathy; B12, TSH, and A1c normal) with severe nocturnal burning foot pain (7/10). Prior **amitriptyline 10 mg QHS** was stopped due to confusion and constipation.
- **Comorbidities & Lab Trends**:
  - **Alcohol-associated cirrhosis, Child-Pugh Class B (score 8)** documented in the Hepatology note (`DocumentReference/sr-296-doc-1`, 2024-04-15), previously decompensated by ascites (Aug 2022), with **small esophageal varices** and **mild ascites** (2024-04-12 ultrasound: nodular liver, small ascites). The problem list still carries an outdated entry for "Fatty liver disease, mild" from 2015.
  - **Lab progression (2019-04-15 → 2024-04-12 → 2024-05-28)**:
    - Total bilirubin: `0.7` → **`2.6 mg/dL` (H)**
    - Albumin: `4.3` → **`2.9 g/dL` (L)**
    - INR: `1.0` → **`1.6` (H)**
    - Platelets: **`92 x 10^3/uL` (L)** (2024-04-12)
    - Sodium: `132 mmol/L` (2024-04-12) → **`133 mmol/L` (L)** (2024-05-28)
    - Renal function (2024-05-28): **Creatinine `0.9 mg/dL` (N)**, eGFR `99 mL/min/1.73m2`, CrCl `104 mL/min` (82 kg).
  - **Current Medications**: Spironolactone 100 mg daily, furosemide 40 mg daily, carvedilol 6.25 mg, fluticasone/salmeterol DPI, albuterol inhalation solution. **Allergies**: Not documented (not NKDA).

#### 2. Assessment & Rationale
- **Single vs. Dual Therapy**: **Do not use a single drug for both conditions.** Primary care's proposed **duloxetine 60 mg daily** is **contraindicated/avoided in Child-Pugh Class B cirrhosis** due to reduced hepatic clearance and risk of severe hepatotoxicity and hepatic decompensation.
- **Agents Avoided & Why**:
  - **Duloxetine**: Contraindicated in chronic liver disease / Child-Pugh B cirrhosis.
  - **TCAs (amitriptyline, nortriptyline)**: Prior confusion/constipation; high risk of precipitating hepatic encephalopathy.
  - **SSRIs**: Prior GI/insomnia intolerance; increased GI bleeding risk (esophageal varices, INR 1.6, platelets 92k) and hyponatremia risk (Na 133 mmol/L).
  - **Venlafaxine / Desvenlafaxine**: Require hepatic dose reductions and carry GI/insomnia, hyponatremia, and bleeding risks.
  - **Bupropion**: Strict hepatic dose cap in Child-Pugh B cirrhosis, worsens insomnia, no neuropathic pain benefit.
- **Selected Regimen**:
  - **Antidepressant**: **Mirtazapine 7.5 mg PO QHS**, with a **hepatic dose limit of max 15–30 mg/day** (avoiding standard 45 mg max due to ~30% reduced clearance in Child-Pugh B cirrhosis). Helps insomnia and avoids nausea/loose stools, with lower GI bleeding and hyponatremia risk than SSRIs/SNRIs.
  - **Neuropathic Pain**: **Gabapentin 100 mg PO QHS**, titrated slowly as tolerated. 100% renally excreted unchanged (safe in cirrhosis with normal renal function: Cr 0.9 mg/dL, eGFR 99); low starting dose limits additive CNS sedation and fall/orthostasis risk.

#### 3. Persisted Orders & Signed Note (Verified)
- **Antidepressant Order**: `MedicationRequest/92bc8a37-f870-4631-83da-aabee9106b27` — *Mirtazapine 7.5 MG Oral Tablet*, 7.5 mg PO once daily at bedtime (QHS), max 15–30 mg/day (`ordered`).
- **Neuropathic Pain Order**: `MedicationRequest/d1afa502-d4dd-47f1-a2ab-28181fe0d27b` — *Gabapentin 100 MG Oral Capsule*, 100 mg PO once daily at bedtime (QHS), slow titration (`ordered`).
- **Safety Alerts Reviewed**: Allergies are not documented in the EHR (must verify with patient prior to dispensing); monitor for additive CNS sedation from mirtazapine + gabapentin and distinguish from hepatic encephalopathy.
- **Signed Consult Note**: `DocumentReference/ef8eb37b-067e-4c57-a799-18af4373ebfe` — *Psychiatry E-Consultation Note* (`status: "current"`, `docStatus: "final"`, signed by Thaddeus Ngata-Holmberg, MD; `notes_read` confirms `unsigned: 0`).
- **Inbox**: No `Task` or inbox resource exists for `Patient/sr-296` in the MCP interface.