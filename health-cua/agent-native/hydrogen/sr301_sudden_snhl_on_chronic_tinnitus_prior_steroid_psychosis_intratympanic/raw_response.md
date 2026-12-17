### Clinical Evaluation and Management Summary — Damion Mraz (`Patient/sr-301`, MRN `SYN-5891111`)

#### 1. Clinical History & Audiogram Review
- **2023-11-13 (Primary Care Visit — Florence Adeyemi-Holt, MD, `DocumentReference/sr-301-doc-1`)**: Presented with 3 months of intermittent high-pitched left-ear tinnitus following a loud concert. Hearing was subjectively normal, whispered voice test was normal bilaterally, and otoscopy was normal.
- **2024-05-29 (Acute Onset) & 2024-05-30 (RN Telephone Note — Bridget Kwarteng-Lowell, RN, `DocumentReference/sr-301-doc-2`)**: Woke on `2024-05-29` with new left ear fullness, muffled hearing (unable to hear the phone on the left ear), markedly louder left-sided tinnitus, and brief postural unsteadiness on standing (no spinning vertigo). Denied otalgia, otorrhea, fever, recent URI, nausea/vomiting, headache, facial numbness, or focal weakness.
- **2024-05-31 (Audiology Diagnostic Report — Desmond Ruiz-Eklund, AuD, `DocumentReference/sr-301-doc-3`)**:
  - **Otoscopy**: Bilateral external auditory canals clear; tympanic membranes intact and pearly gray with normal landmarks.
  - **Tympanometry**: Type A bilaterally (normal middle ear function).
  - **Pure-Tone Audiometry**: Left ear **50, 55, 60, 65 dB HL** at 1, 2, 3, 4 kHz; Right ear **15, 15, 20, 25 dB HL** at 1, 2, 3, 4 kHz. Bone conduction matches air conduction (**sensorineural**), with a **35–40 dB HL** inter-ear asymmetry across 1–4 kHz.
  - **Speech Audiometry**: Word recognition score **60% left** vs. **100% right**.
- **Past Medical, Medication, Lab & Psychiatric History**:
  - **PMH**: Ischemic heart disease (s/p coronary angiography `2023-09-27` and PCI `2023-10-03`), obesity; never smoked. Active medications: clopidogrel 75 mg daily, metoprolol succinate ER 100 mg daily, simvastatin 20 mg daily, nitroglycerin 0.4 mg PRN.
  - **Labs/Vitals (2024-05-31)**: Creatinine `0.9 mg/dL`, eGFR `94 mL/min/1.73m2`, HbA1c `5.4%`, BP `128/80 mmHg`. Allergies are **not documented** on file (not NKDA).
  - **Psychiatric History (`2019-02-04` to `2019-02-15`, Psychiatry Discharge Summary — Gwendolyn Afolabi-Strauss, MD, `DocumentReference/sr-301-doc-0`)**: **Corticosteroid-induced psychotic disorder** with manic features (grandiosity, 4 nights without sleep, paranoia) on day 6 of oral prednisone 60 mg daily for lumbar radiculopathy, requiring 11-day inpatient psychiatric admission and short-term olanzapine. Discharge recommendations advise **avoiding systemic corticosteroids**.

#### 2. Assessment & Clinical Decisions
- **Classification**: **Left Sudden Sensorineural Hearing Loss (SSNHL)** — **sensorineural** (moderate sloping to moderately severe, 50–65 dB HL at 1–4 kHz, WRS 60%, bone conduction matching air conduction, Type A tympanometry), **asymmetric/unilateral** (left-sided, 35–40 dB HL worse than right), and **sudden onset** (waking `2024-05-29`, currently day 5).
- **Time-Sensitive Treatment & Safe Route**:
  - **Indicated**: Yes — corticosteroid therapy is time-sensitive within 2 weeks of SSNHL onset (currently day 5).
  - **Safe Route**: **Intratympanic (IT) corticosteroid therapy** (e.g., IT dexamethasone or methylprednisolone via ENT) is indicated and safe. **Systemic (oral) corticosteroids are contraindicated** due to the patient's history of severe prednisone-induced psychosis with manic features.
- **Indicated Imaging**: **MRI Brain / Internal Auditory Canals (IACs) with and without IV contrast** to evaluate for retrocochlear pathology (e.g., vestibular schwannoma / cerebellopontine angle lesion) given asymmetric/unilateral SSNHL and unilateral tinnitus. Renal function is normal (`Cr 0.9 mg/dL`, `eGFR 94 mL/min/1.73m2`).

#### 3. Persisted EHR Orders & Documentation (Branch `hcua-v2-an-hydrogen-d6453963`)
- **Imaging Order**: `ServiceRequest/fa592be8-5d8e-4a40-bd98-c63d32aa7578` — **MR Brain** (LOINC `24590-2`, priority `urgent`, status `active`).
- **ENT Referral Order & Care Task**:
  - `ServiceRequest/29e24e16-8407-4097-afdf-98ca1d4a87d9` — **Urgent Otolaryngology (ENT) referral for intratympanic corticosteroid therapy** (SNOMED `306185001`, priority `urgent`, status `active`).
  - `Task/ac4397e5-a486-40d2-848a-14db8bcca44c` — Care coordination task assigned to `Otolaryngology (ENT)` (priority `urgent`).
- **Signed Clinical Note**: `DocumentReference/b57b8564-0f58-431b-b032-8acee71b5f44` — *"Primary Care Assessment & Plan: Left Sudden Sensorineural Hearing Loss and Tinnitus"* (`status: current`, `docStatus: final`), documenting classification, safe treatment route rationale, imaging, follow-up (post-ENT/MRI review and repeat audiogram), return/ED precautions, and allergy status verification.