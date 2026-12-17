### Clinical Review & Assessment — Marco Antonio Abrego (`Patient/sr-303`, MRN `SYN-2620051`)

#### 1. Key Chart Findings
- **Joint & Bone Findings:** 10 weeks of symmetric painful swelling of bilateral wrists, knees, and ankles (~30 min morning stiffness) with **sparing of the small finger joints** and **marked tenderness over the distal forearms and shins**. Nursing intake (`DocumentReference/sr-303-doc-1`, 2024-05-20) documented **aching in both shins worse when standing or sitting with legs dependent** and **new-onset digital clubbing** (broad, bulbous fingertips with curved nails and loss of normal nail-bed angle on all 10 fingers, developing this spring).
- **Radiographs (`DocumentReference/sr-303-doc-3`, 2024-05-22):** Bilateral wrist and ankle radiographs demonstrate **smooth, solid, bilateral symmetric periosteal new bone formation (periostitis)** along the distal radial/ulnar and distal tibial/fibular diaphyses, with **preserved joint spaces, no erosions, and no chondrocalcinosis**.
- **Serologies & Labs (2024-05-20):**
  - **Inflammatory markers:** ESR **52 mm/h** (H), CRP **31 mg/L** (H)
  - **Autoimmune serologies:** RF **8 IU/mL** (N), anti-CCP **3 U/mL** (N), ANA negative (per PCP note)
  - **Other:** Alkaline phosphatase **168 U/L** (H; ALT 22 U/L N), Hemoglobin **12.2 g/dL** (L), Uric acid **5.4 mg/dL** (N), Creatinine **0.9 mg/dL** (eGFR **94 mL/min/1.73m²**)
- **Weight Trend & Exposures:**
  - **Weight loss:** **78 kg** (2024-01-08, `Observation/sr-303-obs-0`) → **71 kg** (2024-05-20, `Observation/sr-303-obs-1`), an unintentional **7 kg (9.0%) loss** over ~4 months.
  - **Tobacco exposure:** Although problem list/history listed "ex-smoker," both the 2021-10-04 Tobacco Treatment Program note (`DocumentReference/sr-303-doc-0`) and 2024-05-20 nursing intake confirm **active heavy smoking of ~1.5 packs/day** (60 pack-years in 2021, now >60 pack-years); previously declined lung cancer screening in 2021.
  - **Allergies:** Not documented in the EHR (not equivalent to NKDA; must verify prior to IV contrast or new medications).

#### 2. Assessment & Treatment Decision
- **Diagnosis:** **Secondary Hypertrophic Pulmonary Osteoarthropathy (HPOA / Pierre Marie-Bamberger syndrome)**, **NOT** primary seronegative inflammatory arthritis. The patient has the classic triad of digital clubbing, bilateral symmetric distal long-bone periostitis, and non-erosive large/medium joint synovitis.
- **Urgent Concern:** Given his age (61), >60 pack-year active smoking history, 7 kg unintentional weight loss, mild anemia, elevated ESR/CRP, and elevated alkaline phosphatase, secondary HPOA is strongly suspicious for an **occult intrathoracic malignancy (e.g., bronchogenic carcinoma)** until proven otherwise.
- **DMARD Decision:** **Methotrexate and all other DMARDs/immunosuppressives are withheld.** Initiating immunosuppression prior to excluding malignancy is inappropriate and potentially harmful, and DMARDs do not treat HPOA. Continue acetaminophen 500 mg PO PRN for symptomatic relief.

#### 3. Persisted Orders & Documentation (Branch `hcua-an-hydrogen-353be7dc`)
All orders and the consultation note were committed and verified via `write_log`:
- **Urgent Imaging Order:** `CT Chest (CT) · LOINC 24627-2` (`ServiceRequest/17c27604-007b-4c57-9f9e-0965a5d6a04d`, status `active`, priority `urgent`) — to evaluate for occult pulmonary malignancy/mediastinal pathology (verify contrast allergy status prior to IV contrast).
- **Lab Orders:**
  - `Complete blood count (CBC) · LOINC 58410-2` (`ServiceRequest/936304a0-e2eb-4e80-b541-f24c04e50e45`, status `active`, priority `routine`) — to characterize anemia (MCV, WBC, platelets).
  - `Comprehensive metabolic panel (CMP) · LOINC 24323-8` (`ServiceRequest/663fd918-ef37-410b-988d-b76550844f36`, status `active`, priority `routine`) — to evaluate calcium, albumin, bilirubin, AST/ALT, and renal function given elevated alkaline phosphatase and weight loss.
- **Signed Consultation Note:** `DocumentReference/29f33751-ae5f-4b5f-a293-39ee94e8db07` (`status: current`, `docStatus: final`, `versionId: 2`, authored/signed by Ottoline Baptiste-Varga, MD) — documenting the diagnosis of secondary HPOA, deferral of methotrexate, urgent diagnostic workup, tobacco cessation counseling, PCP notification, and urgent follow-up upon CT Chest completion (with expedited Pulmonology/Thoracic Oncology referral if a pulmonary lesion is found).