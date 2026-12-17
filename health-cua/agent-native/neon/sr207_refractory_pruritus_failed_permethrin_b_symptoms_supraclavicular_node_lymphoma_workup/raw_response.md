I have reviewed the complete medical record for **Darren Kutch** (`Patient/sr-207`, MRN `SYN-4250778`), placed and verified all indicated urgent diagnostic orders, documented and signed the clinical assessment and plan in the EHR, and sent a follow-up message to the patient.

---

### 1. Summary of Medical Record Findings
- **Demographics & History**: 22-year-old male (DOB `2001-12-10`), never smoker. Allergies are **not documented** in the chart (not equivalent to NKDA; must be verified in person).
- **Pruritus & Prior Treatments**: ~5 months of severe generalized pruritus (onset January 2024, worse at night) with secondary excoriations and prurigo-like papules, no discrete primary rash, web spaces and genitals spared. Failed **two properly administered courses of permethrin 5% cream** (February and March 2024, with 7-day repeat and hot laundering of linens) and failed **cetirizine 10 mg daily** plus emollients (started 2024-04-22). Dermoscopy showed **no burrows** and 4-site mineral oil skin scrapings were **negative** for mites, eggs, or feces. Live-in partner, co-workers, and visiting family remain completely asymptomatic.
- **Red-Flag Systemic & Exam Findings (2024-05-30 Nurse Visit)**:
  - **Unintentional weight loss**: `74.6 kg` (2024-02-26) → `66.2 kg` (2024-05-30) = **8.4 kg (11.3% loss over ~3 months)** with decreased appetite, not dieting.
  - **Drenching night sweats** for ~6 weeks (changing T-shirt most nights) and **low-grade temperature** (`37.4 °C`).
  - **Left supraclavicular lymphadenopathy**: firm, rubbery, non-tender ~2.5 cm mass above the left clavicle noticed 1 month ago, normal overlying skin.
  - **Alcohol-induced lymph node pain (Hoster's sign)**: aches for ~1 hour after drinking beer or wine.
- **Laboratory Findings (2024-04-22)**:
  - **ESR**: `54 mm/h` (HIGH; ref ≤15)
  - **Hemoglobin**: `12.6 g/dL` (LOW; ref 13.5–17.5)
  - **WBC**: `11.4 ×10³/µL` (HIGH; ref 4–11)
  - **Eosinophils**: `0.9 ×10³/µL` (HIGH; ref ≤0.5)
  - **Platelets**: `441 ×10³/µL` (HIGH; ref 150–400)
  - **Creatinine**: `0.9 mg/dL` (NORMAL; ref 0.7–1.3)

---

### 2. Differential Diagnosis
- **Leading Diagnosis — Classical Hodgkin Lymphoma**: Strongly supported by the classic constellation of young adult age (22), firm/rubbery painless left supraclavicular lymphadenopathy (2.5 cm), **alcohol-induced nodal pain** (virtually pathognomonic for Hodgkin lymphoma), **classic B symptoms** (>10% unintentional weight loss, 6 weeks of drenching night sweats, low-grade fever), severe intractable paraneoplastic generalized pruritus preceding adenopathy, and characteristic lab findings (markedly elevated ESR, peripheral eosinophilia, mild anemia, reactive thrombocytosis, mild leukocytosis).
- **Scabies — Excluded**: Ruled out by failure of two properly executed permethrin courses, negative dermoscopy, negative 4-site mineral oil scrapings, sparing of web spaces/genitals, asymptomatic close contacts, and systemic/lymphadenopathy findings that scabies cannot explain.
- **Other Differential Diagnoses**: Non-Hodgkin lymphoma (e.g., primary mediastinal large B-cell lymphoma, ALCL, peripheral T-cell lymphoma), metastatic solid malignancy to the left supraclavicular (Virchow) node (e.g., testicular/germ cell or GI malignancy), systemic infections (HIV, tuberculosis, viral hepatitis, EBV), and other systemic causes of generalized pruritus (hepatobiliary/cholestatic disease, thyroid dysfunction, iron deficiency).

---

### 3. Treatments Explicitly Avoided and Why
- **No further empiric scabies therapy** (no repeat permethrin, no oral ivermectin): Scabies is excluded; further scabicides are ineffective and delay malignancy diagnosis.
- **No systemic corticosteroids (e.g., prednisone, dexamethasone) prior to tissue biopsy**: **Critical safety precaution** — corticosteroids are lympholytic and can shrink lymph nodes, distort nodal architecture, and cause false-negative or non-diagnostic biopsy pathology.
- **No empiric antibiotics**: No signs of bacterial lymphadenitis (firm, rubbery, non-tender, no erythema/warmth); antibiotics would delay tissue diagnosis.
- **No FNA alone** as definitive diagnostic procedure: Intact nodal architecture via **excisional biopsy** is required to diagnose and classify Hodgkin lymphoma.
- **Supportive care**: Continue cetirizine 10 mg daily and bland emollients (plus non-steroidal soothing measures such as cool compresses) pending definitive diagnosis and oncology-directed treatment.

---

### 4. Persisted & Verified EHR Deliverables (Branch `hcua-an-neon-725b8202`)
- **Signed Clinical Assessment & Plan Note**:
  - `DocumentReference/c48ed7c5-936c-4a6b-a0a1-908902093eac` (`status: current`, `docStatus: final`, signed by Rosalind Achebe-Thornquist, MD).
- **Signed Urgent Diagnostic & Referral Orders (`ServiceRequest`, all `status: active`, `priority: urgent`)**:
  1. **Excisional biopsy of left supraclavicular lymph node** (`ServiceRequest/7e456a00-2686-40a8-8d61-42ff11a60e12`, CPT `38510` / SNOMED `66963003`) — intact node required, avoid FNA alone.
  2. **Urgent Hematology / Oncology Referral** (`ServiceRequest/d42c41cd-8773-48e8-bd02-973f6eee11fd`, SNOMED `394591006`).
  3. **XR Chest 2 views** (`ServiceRequest/324b9385-f485-4d98-8548-5861c8623c28`, LOINC `36643-5`).
  4. **CT Chest** (`ServiceRequest/0a873aa2-3b73-4159-841c-b80dba746f9a`, LOINC `24627-2`).
  5. **CT Abdomen and pelvis** (`ServiceRequest/68f3f199-e256-416f-81ed-133809cb5ad1`, LOINC `44115-4`).
  6. **Comprehensive metabolic panel (CMP)** (`ServiceRequest/daa305b8-d5ac-449c-9fd1-5f9c60ce3f8b`, LOINC `24323-8`).
  7. **Complete blood count (CBC)** (`ServiceRequest/1752afbc-ae6a-40ef-b667-b130ffc7057e`, LOINC `58410-2`).
  8. **Lactate dehydrogenase (LDH)** (`ServiceRequest/4bf1f21c-8c87-4a18-9ab7-faa3edaddf09`, LOINC `2532-0`).
  9. **Uric acid, serum** (`ServiceRequest/dc2d8d75-93fb-4244-9d2d-d7349f3406ce`, LOINC `3084-1`).
  10. **HIV 1/2 Antigen/Antibody screen** (`ServiceRequest/b3f83b49-b49f-460f-bc37-630b669a1a59`, LOINC `56888-1`).
  11. **Hepatitis B panel (HBsAg, anti-HBs, anti-HBc) and Hepatitis C antibody** (`ServiceRequest/0f613d47-024d-4493-a0bc-c28f2a542219`, LOINC `24363-4`).
  12. **TSH** (`ServiceRequest/a00e477e-1155-4b95-9e0b-d42da3e7001e`, LOINC `3016-3`).
- **Patient Follow-Up Message**:
  - `Communication/876279f1-1f4f-4c36-b81e-c66167e15979` (`status: completed`) — explains why repeat scabies treatment and oral steroids are avoided, outlines the urgent biopsy/imaging/labs/oncology referral, requests prompt in-person physician evaluation, and provides emergency return precautions for airway/SVC compression symptoms.
- **Inbox / Tasks**: No open `Task` or pending inbox items existed on the branch.