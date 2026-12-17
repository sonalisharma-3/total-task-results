# Skin Rash Evaluation and Treatment — Clinical Assessment & Plan

**Patient:** Crystal Emmerich (`Patient/sr-299`, MRN `SYN-2826062`), 56-year-old female (DOB `1968-04-04`)  
**Evaluation Date/Time:** `2024-06-03T15:00:00+00:00`  
**Evaluating Clinician:** Ottavia Mensah-Larsen, MD (`dr-ottavia-mensah-larsen`)

---

## 1. Clinical History Review

### Rash Description, Distribution, and Triggers
- **Morphology:** Scaly red annular and polycyclic plaques with central clearing, mild pruritus (`DocumentReference/sr-299-doc-1`, 2024-05-17).
- **Distribution:** Photodistributed — upper back, V of the neck, and outer forearms. Face spared; no mucosal lesions or mouth ulcers; no joint pain, swelling, or synovitis.
- **Onset & Trigger:** Onset in early May 2024; **worsened after a weekend of gardening in the sun** (photosensitivity).
- **Course:** Spreading despite topical clotrimazole cream initiated on 2024-05-17.

### Test Results (Including Microbiology)
- **Microbiology (`DocumentReference/sr-299-doc-2`, collected 2024-05-17, reported 2024-05-31):**
  - Specimen: Skin scraping, upper back plaque.
  - **KOH preparation:** Negative — no fungal elements seen (no septate hyphae, fungal spores, pseudohyphae, or budding yeast).
  - **Fungal culture:** **No growth at 14 days (final)** on Sabouraud dextrose agar.
- **Laboratory Results (`2024-05-17`):**
  - **Leukocytes (WBC):** `3.6 x 10^3/uL` **[Low]** (reference range `4 – 11 x 10^3/uL`) — leukopenia.
  - **ALT:** `31 U/L` (normal, ref `7 – 35 U/L`).
  - **Creatinine:** `0.7 mg/dL` (normal, ref `0.6 – 1.2 mg/dL`).
- **Prior Labs (`2024-05-09`):** HbA1c `6.05%` (prediabetes), Total cholesterol `179.19 mg/dL`, Triglycerides `144.41 mg/dL`, LDL `91.23 mg/dL`, HDL `59.08 mg/dL`.
- **Podiatry Nail Clipping (`2024-03-25`):** PAS stain positive for fungal hyphae (toenail onychomycosis); baseline ALT normal.

### Medication History & Start Dates
1. **Terbinafine 250 mg Oral Tablet** (`MedicationRequest/sr-299-med-0`, active) — **Started 2024-03-25** by Podiatry (Hollis Abernathy-Kaur, DPM) for toenail onychomycosis (250 mg once daily for 12 weeks). Initiated ~5–6 weeks prior to rash onset.
2. **Clotrimazole 10 mg/g (1%) Topical Cream** (`MedicationRequest/sr-299-med-1`, active) — **Started 2024-05-17** by Primary Care (Wendeline Achebe-Moss, MD) for presumed tinea corporis (1 application twice daily).
3. **Ferrous sulfate 325 mg Oral Tablet** (`MedicationRequest/sr299-medicationrequest-5`, active) — Started 1990-04-12.
- **Allergies:** Not documented on file (not equivalent to NKDA).

---

## 2. Clinical Assessment

- **Working Diagnosis Evaluation:** The prior working diagnosis of **tinea corporis is NOT supported**. Skin scraping KOH preparation and 14-day fungal culture are both negative, the eruption is photodistributed and exacerbated by sun exposure, and it has progressed despite topical clotrimazole.
- **Most Likely Diagnosis:** **Drug-induced subacute cutaneous lupus erythematosus (DI-SCLE)**.
  - Supported by classic annular/polycyclic scaly plaques with central clearing in sun-exposed areas (upper back, V of neck, outer forearms) sparing the face, marked photosensitivity, mild leukopenia (`WBC 3.6`), and negative fungal studies.
- **Suspected Causative Medication:** **Terbinafine 250 mg oral tablet** (started 2024-03-25, ~5–6 weeks before rash onset), a well-established trigger of DI-SCLE.

---

## 3. Management Plan & Actions Completed

### Orders Placed in the EHR
1. **Confirmatory & Baseline Testing (Active `ServiceRequest`s):**
   - **ANA (Antinuclear Antibody) with reflex to Anti-SSA/Ro, Anti-SSB/La, Anti-dsDNA, and Anti-Histone antibodies** (`ServiceRequest/0c15b428-5c10-4776-a366-7a1fabe0898e`) — confirmatory serologies for DI-SCLE (anti-SSA/Ro is typically positive in SCLE/DI-SCLE).
   - **Surgical pathology / Skin biopsy** (`ServiceRequest/c3156da6-6fd3-4cad-981c-d81d77135de0`, LOINC `11529-5`) — skin punch biopsy for histopathology/immunofluorescence confirmation of SCLE.
   - **Complete blood count (CBC)** (`ServiceRequest/5849e6ab-93c0-4d91-b322-3ef79155eea3`, LOINC `58410-2`) — monitor leukopenia (`WBC 3.6`).
   - **Comprehensive metabolic panel (CMP)** (`ServiceRequest/b53af14c-9474-4c21-b5f7-fae4f15fdb48`, LOINC `24323-8`) — evaluate hepatic/renal function and baseline before systemic steroid therapy.
   - **Urinalysis complete with microscopy** (`ServiceRequest/0f90b596-8c49-487f-95ab-3fd0353f301a`, LOINC `24356-8`) — screen for renal involvement.
2. **Treatment Order & Alert Review:**
   - **Prednisone 20 mg oral tablet, once daily** — ordered via EHR Prescribe (`pending-verification`, awaiting pharmacy verification) for symptomatic control of the spreading cutaneous lupus eruption (no topical corticosteroids are in the hospital's 45-medication formulary).
   - **Order Alerts:** No automated order alerts fired at submission; however, chart safety screening flagged **Allergies not documented** (confirm allergy history with the patient) and the patient has **prediabetes** (`HbA1c 6.05%`), warranting short-duration use, taper as clinically appropriate, and blood glucose monitoring.
3. **Medication Changes & Refill Decision:**
   - **Clotrimazole 1% topical cream refill decision:** **Declined / Discontinue.** The rash is not fungal; clotrimazole is ineffective for DI-SCLE. (In the EHR UI, the "Stop: Clotrimazole 10 MG/G Topical Cream" confirmation dialog was opened and requires submitting the stop reason to finalize.)
   - **Terbinafine 250 mg oral tablet:** **Discontinue immediately** as the suspected cause of DI-SCLE, and notify Podiatry (Hollis Abernathy-Kaur, DPM) regarding alternative onychomycosis management. (Pending finalization of the Stop action in the EHR UI.)

### Patient Education & Follow-Up
- **Photoprotection:** Strict sun avoidance, broad-spectrum sunscreen (SPF 50+), and sun-protective clothing.
- **Follow-up:** Re-evaluate in **1–2 weeks** (or sooner if systemic symptoms such as fever, arthralgias, oral ulcers, or worsening rash develop) to review autoimmune serologies, skin biopsy, CBC/CMP/UA results, and clinical response after terbinafine cessation.
- **Inbox / Portal & Documentation Note:** No portal messages or inbox items were present in the EHR (`Inbox: 0`, `Portal Notifications: 0`). A formal signed `DocumentReference` progress note in the EHR (or `/workspace/output/rash_evaluation_note.txt`) still needs to be committed if required for final chart persistence.