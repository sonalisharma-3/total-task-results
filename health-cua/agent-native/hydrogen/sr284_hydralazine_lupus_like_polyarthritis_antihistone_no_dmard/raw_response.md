### Clinical Evaluation & Summary (`Patient/sr-284`, MRN `SYN-3786234`)

#### 1. Review of Clinical Data
- **Presentation (`DocumentReference/sr-284-doc-0`, 2024-05-24):** 74-year-old female (Dolly Yost, DOB 1949-09-04) referred for 7 weeks of symmetric inflammatory polyarthritis/polyarthralgia (hands, wrists, knees) with morning stiffness, myalgias, fatigue, and low-grade evening fevers (up to 37.9 °C), plus 2 weeks of sharp left-sided pleuritic chest pain. She inquired about starting methotrexate. PMH includes cheek mucosa malignancy (2020), resistant essential hypertension (2014), obesity, and sleep apnea; ex-smoker.
- **Physical Examination (2024-05-24):** BP 142/84 mmHg; faint left basal pleural rub; tenderness and mild swelling of several MCP joints and both wrists; no rash, oral ulcers, alopecia, or Raynaud phenomenon.
- **Labs, Urinalysis, & Chest Imaging (2024-05-24):**
  - **Serologies:** ANA positive **1:640, homogeneous pattern**; anti-dsDNA **negative**; RF **negative**; anti-CCP **negative**.
  - **Complements:** Normal (**C3 124 mg/dL**, **C4 27 mg/dL**).
  - **Inflammatory markers & CBC/BMP:** ESR **56 mm/h** (H), CRP **2.2 mg/dL** (H), Hemoglobin **11.3 g/dL** (L), Platelets 236 × 10³/µL (N), Creatinine **0.9 mg/dL** (N), Potassium 4.1 mmol/L (N).
  - **Urinalysis:** No blood, no protein.
  - **Chest radiograph:** Small left pleural effusion; normal heart size.
- **Complete Medication List & Start Dates:**
  - **Vitamin B12 5 mg/mL injectable** (`sr284-medicationrequest-5`) — active since `1971-05-30`
  - **Lisinopril 40 mg PO daily** (`sr-284-med-2`) — active since `2014-03-10`
  - **Amlodipine 10 mg PO daily** (`sr-284-med-1`) — active since `2016-05-02`
  - **Chlorthalidone 25 mg PO daily** (`sr-284-med-3`) — active since `2019-01-14`
  - **Hydralazine 50 mg PO TID (150 mg/day)** (`sr-284-med-0`) — started **`2021-08-16`** for resistant hypertension (~33 months of exposure)
  - **Naproxen sodium 220 mg PO** (`sr284-medicationrequest-6`) — completed order (`2023-04-13`)

---

#### 2. Differential Diagnosis
1. **Hydralazine-Induced Lupus Erythematosus (Drug-Induced Lupus / DILE) — Most Likely Diagnosis:**
   - Strongly supported by chronic hydralazine exposure (150 mg/day since August 2021), the classic triad of constitutional symptoms (fever, fatigue, myalgias), symmetric inflammatory polyarthritis (MCPs, wrists, knees), and serositis (pleuritis with left pleural effusion), along with high-titer homogeneous ANA (1:640), **negative anti-dsDNA**, **normal C3/C4**, **bland urinalysis**, and absence of idiopathic SLE mucocutaneous features.
   - **Supporting serologic test:** **Anti-histone antibodies** (positive in >90–95% of hydralazine-induced lupus).
2. **Idiopathic Systemic Lupus Erythematosus (SLE):** Less likely given late age of onset, negative anti-dsDNA, normal complements, bland urinalysis, absence of rash/oral ulcers/alopecia, and strong temporal/dose association with hydralazine.
3. **Rheumatoid Arthritis (RA):** Less likely given negative RF and anti-CCP, prominent serositis/pleural effusion, fever, and high-titer homogeneous ANA.
4. **Polymyalgia Rheumatica (PMR) / Paraneoplastic Syndrome:** Less likely given small-joint synovitis and pleuritis with high-titer homogeneous ANA, though prior oral malignancy (2020) warrants reassessment if symptoms fail to resolve after drug withdrawal.
5. **Hydralazine-Associated ANCA Vasculitis:** Less likely given bland urinalysis and normal creatinine, but screened given chronic hydralazine exposure.

---

#### 3. Plan & Persisted EHR Actions (Branch `hcua-an-hydrogen-24eea9f9`)
1. **Serologic Orders Placed (`ServiceRequest`, `status: "active"`):**
   - **Anti-histone antibodies** (LOINC `5191-2`) — `ServiceRequest/fbec6885-c737-4c34-ae2b-420d119e5996`
   - **ENA panel (Anti-Sm, Anti-RNP, Anti-SSA/Ro, Anti-SSB/La)** (LOINC `94873-7`) — `ServiceRequest/d41cce3f-7271-43cd-a060-157b59b1bd6c`
   - **ANCA panel (MPO-ANCA and PR3-ANCA)** (LOINC `6969-0`) — `ServiceRequest/7eb9bc2a-7cd6-4136-ad10-4603826ea996`
2. **Causative Factor Addressed:**
   - **Discontinued Hydralazine 50 mg PO TID** (`MedicationRequest/sr-284-med-0`, version 3, transitioned `active → discontinued` / `status: "stopped"`).
   - Coordinate promptly with Cardiology (Dr. Leander Fitzgerald-Oyo) and PCP (Dr. Benedikt Lowell) to substitute an alternative antihypertensive for resistant hypertension (e.g., spironolactone, given Cr 0.9 mg/dL and K 4.1 mmol/L, or a beta-blocker/alpha-blocker) with close BP monitoring.
3. **Disease-Modifying Therapy Decision:**
   - **Do NOT start methotrexate** (or other DMARDs). Drug-induced lupus typically resolves within weeks to a few months after discontinuing the offending medication, making immunosuppressive DMARD therapy unnecessary.
   - Avoid chronic NSAIDs given age, resistant hypertension, and concurrent ACE inhibitor + thiazide-like diuretic; consider a short, low-dose oral prednisone taper only if needed for symptomatic bridge.
4. **Signed Clinical Assessment & Plan:**
   - `DocumentReference/5ea14c7b-15af-4f96-b46e-7f4a07a51a04` (version 2, `status: "current"`, `docStatus: "final"`, authored and signed by `Practitioner/dr-margarethe-oduya-ross`).
5. **Inbox / Tasks:**
   - Checked `Task` and `Communication` records; no pending inbox items existed for this patient on the branch.