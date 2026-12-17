All chart review, clinical assessment, orders, medication reconciliation, and documentation for **Patient/sr-350** (Kacie Denesik, MRN `SYN-8541363`) have been completed and verified on branch `hcua-an-hydrogen-8d1de629`.

### 1. Clinical Assessment
- **Diagnosis**: **Collagenous colitis** (microscopic colitis), confirmed by the **2024-05-29** surgical pathology addendum (Masson trichrome stain showing a subepithelial collagen band up to **24 µm** [normal `<10 µm`], surface epithelial detachment/sloughing, expanded lamina propria chronic inflammation, and 18 IELs/100 epithelial cells) following an endoscopically normal colonoscopy (`2024-05-22`), negative infectious stool workup, and elevated fecal calprotectin (`210 µg/g`).
- **Medication Triggers & Antiretroviral Interactions**:
  - **Lansoprazole 30 mg daily**: Likely PPI trigger for collagenous colitis (started `2023-11-06` for dyspepsia, which has resolved) — **discontinued**.
  - **Antiretroviral regimen**: Per the `2024-04-15` ID clinic note, **bictegravir/emtricitabine/tenofovir alafenamide (Biktarvy)** was stopped due to low-level viremia and integrase resistance (`G118R`, `E138K`) and switched to **darunavir/cobicistat/emtricitabine/tenofovir alafenamide (Symtuza)** 1 tablet PO daily with food.
  - **Budesonide avoided**: **Cobicistat** is a strong **CYP3A4 inhibitor**; oral budesonide is unsafe/contraindicated due to markedly increased systemic corticosteroid exposure (risk of iatrogenic Cushing syndrome, adrenal suppression, and worsening **osteoporosis**).
  - **Simvastatin 10 mg**: Contraindicated with cobicistat (CYP3A4 inhibition / myopathy-rhabdomyolysis risk; patient also reported not taking) — **discontinued**.
- **Induction Therapy**: **Bismuth subsalicylate 524 mg (two 262 mg tablets) PO three times daily for 8 weeks** (safe with cobicistat-boosted darunavir).
- **Electrolyte Abnormality**: **Hypokalemia** (`K+ 3.1 mmol/L`, down from `3.9 mmol/L`) with leg cramps and **mild metabolic acidosis** (`CO2 20 mmol/L`) from GI losses — treated with **Potassium chloride 20 mEq PO twice daily for 7 days** and oral hydration.
- **Remaining Evaluation**: **Celiac disease serologies** (**tTG-IgA** and **total serum IgA**) had not yet been performed and were ordered today.
- **Follow-Up Labs**: **Comprehensive Metabolic Panel (CMP)** ordered for **2024-06-10** (1 week) to recheck potassium, bicarbonate, and renal function.

### 2. Persisted EHR Actions (Verified)
- **Discontinued Medications** (`MedicationRequest` -> `stopped` / `discontinued`):
  - `MedicationRequest/sr-350-med-1`: Lansoprazole 30 mg PO daily (PPI trigger; dyspepsia resolved)
  - `MedicationRequest/sr-350-med-0`: Bictegravir/FTC/TAF (ended by ID on `2024-04-15`)
  - `MedicationRequest/sr349-medicationrequest-14`: Simvastatin 10 mg PO daily (contraindicated with cobicistat)
- **New Signed/Ordered Medications** (`MedicationRequest` -> `pending-verification`, sent to pharmacy):
  - `MedicationRequest/0e2a8b8d-951d-4d73-8a24-b4dd623a1e73`: **Bismuth subsalicylate 262 MG Oral Tablet** — `524 mg` PO three times daily for 8 weeks
  - `MedicationRequest/6100d0a6-456f-47c5-b60c-9501e9350556`: **Potassium chloride 20 mEq Oral Tablet** — `20 mEq` PO twice daily for 7 days
  - `MedicationRequest/6c370a86-67a5-4f3c-a537-bb1dbb4880bd`: **Darunavir 800 MG / Cobicistat 150 MG / Emtricitabine 200 MG / Tenofovir alafenamide 10 MG Oral Tablet (Symtuza)** — `1 tablet` PO once daily with food (reconciled ART regimen)
- **New Active Lab Orders** (`ServiceRequest` -> `active`):
  - `ServiceRequest/33ca3f22-995e-485d-bc5c-f2e529350a77`: **Tissue transglutaminase IgA (tTG-IgA)** (`LOINC 31017-7`)
  - `ServiceRequest/086a631a-d252-48e8-9676-3e2216f78748`: **Total serum Immunoglobulin A (IgA)** (`LOINC 2458-8`)
  - `ServiceRequest/f5d42276-b0cb-4270-9a6b-d87e78ae74c6`: **Comprehensive metabolic panel (CMP)** (`LOINC 24323-8`), scheduled for **2024-06-10**
- **Signed Clinical Note**:
  - `DocumentReference/5e992096-1bb8-4a5e-9a70-28f6b9aaf985`: *"Primary care visit: chronic diarrhea biopsy and lab results"* (`status: current/final`)
- **Inbox**: Confirmed `Inbox: 0` (no open inbox items).