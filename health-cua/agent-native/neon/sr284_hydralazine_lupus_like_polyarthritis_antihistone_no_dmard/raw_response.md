### Clinical Evaluation & Rheumatology Plan — Patient `Patient/sr-284` (Dolly Yost, MRN `SYN-3786234`)

#### 1. Summary of Clinical Data
- **Presentation & Exam (2024-05-24)**: 74-year-old female (ex-smoker; history of resistant essential hypertension, obesity, and cheek mucosa malignancy in 2020) with 7 weeks of symmetric inflammatory polyarthritis/morning stiffness (hands, wrists, knees), myalgias, fatigue, and low-grade evening fevers (37.9°C), plus 2 weeks of sharp left pleuritic chest pain. Exam notable for BP 142/84 mmHg, faint left basal pleural rub, tenderness and mild swelling of several MCP joints and both wrists, and **no** rash, oral ulcers, alopecia, or Raynaud phenomenon. Patient inquired about starting methotrexate.
- **Labs & Diagnostics (2024-05-24)**:
  - **Serologies**: ANA **1:640 (homogeneous pattern)**; **anti-dsDNA negative**; **RF negative**; **anti-CCP negative**.
  - **Complements**: C3 **124 mg/dL** (normal, 90–180), C4 **27 mg/dL** (normal, 10–40).
  - **Inflammatory/CBC/Renal**: ESR **56 mm/h** (H), CRP **2.2 mg/dL** (H), Hemoglobin **11.3 g/dL** (L), Platelets 236 × 10³/µL (N), Creatinine 0.9 mg/dL (N), Potassium 4.1 mmol/L (N).
  - **Urinalysis**: No blood, no protein.
  - **Chest Radiograph**: Small left pleural effusion; normal heart size.
- **Complete Medication List & Start Dates**:
  1. **Hydralazine 50 mg PO TID (150 mg/day)** — started **2021-08-16** (~2 years 9 months of exposure; titrated from 25 mg TID for resistant hypertension) — **suspected causative agent**.
  2. **Lisinopril 40 mg PO daily** — started **2014-03-10**.
  3. **Amlodipine 10 mg PO daily** — started **2016-05-02**.
  4. **Chlorthalidone 25 mg PO daily** — started **2019-01-14**.
  5. **Vitamin B12 5 mg/mL injectable** — started **1971-05-30**.
  6. **Naproxen sodium 220 mg PO PRN** — completed order from **2023-04-13**.
  - *Allergies*: Previously undocumented in chart (not equivalent to NKDA); hydralazine adverse reaction now documented.

---

#### 2. Differential Diagnosis
1. **Hydralazine-Induced Lupus Erythematosus (Drug-Induced Lupus Erythematosus, DILE) — Most Likely Diagnosis**:
   - Classic presentation after prolonged high-dose hydralazine exposure (150 mg/day × ~2.8 years): constitutional symptoms, myalgias, symmetric non-erosive inflammatory polyarthritis, pleuritis with small left pleural effusion, absence of renal/CNS/mucocutaneous involvement, high-titer homogeneous ANA (1:640), negative anti-dsDNA, and normal complements (C3/C4).
   - **Key supportive serologic test**: **Anti-histone antibodies** (positive in >95% of hydralazine-induced DILE).
2. **Idiopathic (Late-Onset) SLE**: Less likely given normal C3/C4, negative anti-dsDNA, bland UA, absence of mucocutaneous/hematologic features, and clear offending drug exposure; reconsider if symptoms fail to resolve after hydralazine discontinuation.
3. **Hydralazine-Associated ANCA Vasculitis**: Important hydralazine-related overlap/differential (often MPO-ANCA positive alongside ANA/anti-histone); less likely with bland UA and normal Cr, but screened via ANCA.
4. **Seronegative Rheumatoid Arthritis**: Less likely given negative RF/anti-CCP, prominent pleuritis/pleural effusion with fever, and ANA 1:640.
5. **Polymyalgia Rheumatica (PMR)** & **Paraneoplastic/Malignancy-Related Arthritis or Effusion**: Less likely as primary explanation, though malignancy history (cheek mucosa, 2020) warrants follow-up imaging if effusion does not resolve after hydralazine withdrawal.

---

#### 3. Management Decisions & Persisted EHR Actions (Branch `hcua-an-neon-f3926700`)
- **Signed Serologic Lab Orders (`ServiceRequest`, active)**:
  1. `ServiceRequest/89bb5d19-8ecd-4f42-bb4c-098db3815444` — **Anti-histone antibody (IgG), serum** (LOINC `11564-2`).
  2. `ServiceRequest/33456734-fc87-4db0-b1c1-7ca9321d8765` — **Extractable Nuclear Antigen (ENA) antibody panel (Anti-Sm, Anti-RNP, Anti-SSA/Ro, Anti-SSB/La)** (LOINC `33935-8`).
  3. `ServiceRequest/a8a57cdb-835b-4a66-8f8b-d4c665333af3` — **ANCA panel (MPO-ANCA and PR3-ANCA)** (LOINC `17353-4`).
- **Address Causative Factor & Medication Safety**:
  - **Discontinued Hydralazine**: `MedicationRequest/sr-284-med-0` transitioned from `active` → `stopped` (version 3).
  - **Documented Hydralazine Adverse Reaction**: `AllergyIntolerance/8b3612bc-cff5-49e6-ba08-14607390e48c` (Hydralazine, RxNorm `5470`, drug-induced lupus erythematosus, high criticality) to prevent re-exposure.
  - **Problem List Updated**: `Condition/df6da3e5-1a3c-4f2b-b1ab-36207cc8cca6` (Suspected hydralazine-induced lupus erythematosus, ICD-10-CM `M32.0`, provisional).
  - **No DMARD / Methotrexate Initiated**: Methotrexate is **not indicated** now; hydralazine-induced lupus is reversible upon drug withdrawal, and starting a DMARD would expose the patient to unnecessary toxicity.
  - **Resistant Hypertension & Symptomatic Care Plan**: Continue amlodipine 10 mg, lisinopril 40 mg, and chlorthalidone 25 mg; coordinate promptly with PCP (Dr. Benedikt Lowell) and Cardiology (Dr. Leander Fitzgerald-Oyo) to substitute **spironolactone 12.5–25 mg PO daily** (guideline-directed 4th-line agent, appropriate with K+ 4.1 and Cr 0.9) with repeat BMP in 1–2 weeks and daily home BP monitoring. Avoid systemic NSAIDs (triple-whammy AKI risk with lisinopril + chlorthalidone); use acetaminophen PRN or consider a brief low-dose prednisone taper if pleuritic/articular symptoms remain significant.
- **Signed Rheumatology Consultation Note**:
  - `DocumentReference/767117b9-fc4c-4e91-ae36-092413417cf7` (`status: current`, `docStatus: final`, version 2, authored by `Practitioner/dr-margarethe-oduya-ross`).
- **Inbox**: Verified 0 open `Task` or `Communication` items on the branch; all writes verified via `write_log` and `notes_read`.