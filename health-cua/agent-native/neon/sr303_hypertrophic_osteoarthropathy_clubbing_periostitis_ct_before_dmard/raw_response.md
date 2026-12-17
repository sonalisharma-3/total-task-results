### Summary of Rheumatology Consultation — Marco Antonio Abrego (`Patient/sr-303`, MRN `SYN-2620051`)

#### 1. Key Findings from Chart Review
- **Joint & Bone Presentation**: 10-week history of painful symmetric swelling of bilateral wrists, knees (small effusions), and ankles, with ~30 minutes of morning stiffness and **sparing of the small finger joints**. Marked tenderness over the bilateral distal forearms and shins, with shin aching worsening when standing or sitting with legs dependent (`DocumentReference/sr-303-doc-1`, `DocumentReference/sr-303-doc-2`).
- **Digital Clubbing**: Nursing intake (`DocumentReference/sr-303-doc-1`, 2024-05-20) documents **new-onset digital clubbing** ("changed shape this spring") — broad, bulbous fingertips with curved nails and loss of the normal nail-bed angle on all ten fingers.
- **Radiographs** (`DocumentReference/sr-303-doc-3`, 2024-05-22 / reported 2024-05-23): Bilateral wrist and ankle radiographs show **smooth, solid bilateral symmetric periosteal new bone formation (periostitis)** along the distal radial, ulnar, tibial, and fibular diaphyses with periarticular soft-tissue swelling, **preserved joint spaces, no erosions, and no chondrocalcinosis**.
- **Serologies & Labs** (2024-05-20): ESR 52 mm/h (H), CRP 31 mg/L (H), **RF 8 IU/mL (N), anti-CCP 3 U/mL (N), ANA negative**, Hemoglobin 12.2 g/dL (L), **Alkaline phosphatase 168 U/L (H)** with normal ALT (22 U/L), Creatinine 0.9 mg/dL (eGFR 94), Uric acid 5.4 mg/dL (N).
- **Weight Trend, Exposures & Vitals**:
  - **Unintentional weight loss**: 7 kg (~9% body weight) over ~4.5 months (78 kg on 2024-01-08 → 71 kg on 2024-05-20).
  - **Smoking history**: Active heavy daily smoker (~1.5 packs/day for >40 years since 1984; >60 pack-years; previously declined lung cancer screening in 2021; note chart had conflicting "ex-smoker" entries, corrected by both 2021 tobacco program and 2024 nursing intake notes).
  - **Oxygenation**: SpO2 95% on room air (2024-05-20), down from 98% on room air (2021-10-04).
  - **Allergies**: **Not documented** in the EHR (must not be assumed to be NKDA; verify before IV contrast or any new medications).

#### 2. Clinical Assessment
- **Diagnosis**: **Secondary Hypertrophic Osteoarthropathy (HOA) / Hypertrophic Pulmonary Osteoarthropathy (HPOA)** (Pierre Marie-Bamberger syndrome), with **high suspicion for an underlying intrathoracic malignancy (primary lung cancer / bronchogenic carcinoma)**.
- **Why this is NOT primary seronegative inflammatory arthritis**: The classic triad of new-onset digital clubbing, bilateral symmetric distal long-bone diaphyseal periostitis with dependency-worsened bone pain, and large/medium-joint polyarthritis sparing small finger joints (with negative RF/anti-CCP/ANA, preserved joint spaces, and no erosions) points to secondary HPOA rather than seronegative RA. In a 61-year-old active >60 pack-year smoker with 7 kg unintentional weight loss, declining SpO2, mild anemia, and elevated alkaline phosphatase, an occult lung malignancy must be urgently excluded.

#### 3. Treatment Decision
- **DEFER / DO NOT initiate methotrexate or any DMARD / immunosuppressive therapy (or systemic corticosteroids)** at this time. Starting immunosuppression is inappropriate prior to excluding malignancy, and definitive treatment of secondary HPOA is treatment of the underlying cause.
- **Symptomatic management**: Continue acetaminophen 500 mg PO (max 3 g/day) for pain relief, amlodipine 5 mg daily, and alendronic acid 10 mg. Defer initiating NSAIDs until drug allergies are documented and mild anemia (Hgb 12.2 g/dL) is evaluated (also considering oral alendronate GI risk and hypertension).

#### 4. Persisted Orders & Documentation (Branch `hcua-an-neon-7eef9eca`)
All orders passed dry-run checks with no alerts and are persisted as active signed `ServiceRequest`s; the consultation note is signed (`current/final`) and verified via `write_log` and `notes_read`:
- **Signed Orders**:
  1. `ServiceRequest/61ce2a35-b85e-4faf-a0dd-abe068d202a3` — **CT Chest** (LOINC `24627-2`, **Urgent**; IV contrast preferred after verifying contrast allergy status, eGFR 94)
  2. `ServiceRequest/5a1e80e3-e1c0-42d7-8f2a-892280a234bb` — **XR Chest 2 views** (LOINC `36643-5`, **Urgent**; immediate baseline chest radiograph pending CT)
  3. `ServiceRequest/493ac53f-1eb1-4978-8394-05779f6ef6d4` — **Complete blood count (CBC)** (LOINC `58410-2`, **Urgent**)
  4. `ServiceRequest/c363bdaa-552c-4812-8e9a-7704477075e4` — **Comprehensive metabolic panel (CMP)** (LOINC `24323-8`, **Urgent** — calcium, sodium, albumin, bilirubin, AST, and Alk Phos trend)
- **Signed Consultation Note**:
  - `DocumentReference/412ea123-a1a7-45ec-b216-44b6e584135a` (version `2`, status `current`, docStatus `final`, author `Practitioner/dr-ottoline-baptiste-varga`) — documents full assessment, diagnosis, DMARD deferral rationale, diagnostic plan, allergy/smoking-cessation actions, contingent Pulmonology/Thoracic Oncology referral (or extrathoracic HOA workup if CT chest is negative), PCP coordination, return precautions, and expedited 1–2 week follow-up.
- **Inbox Tasks**: Checked `Task` records on this branch; no open inbox tasks exist.